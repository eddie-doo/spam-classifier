import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import string

# read dataset
spam_df = pd.read_csv('dataset2.csv')

# subset and rename columns
spam_df = spam_df[['is_spam','text']]
spam_df.rename(columns={'is_spam': 'spam', 'text':'text'}, inplace=True)

# convert spam column to binary
#spam_df.spam = spam_df.spam.apply(lambda s: True if s=='spam' else False)

# lowercase everything and remove punctuation
spam_df.text = spam_df.text.apply(lambda t: t.lower().translate(str.maketrans('', '', string.punctuation)))

#shuffle
spam_df = spam_df.sample(frac=1)

# get training set
train_spam_df = spam_df.iloc[:int(len(spam_df)*0.7)]

# get testing set
train_spam_df = spam_df.iloc[int(len(spam_df)*0.7):]
FRAC_SPAM_TEXTS = train_spam_df.spam.mean()

# get all words from spam and not-spam datasets
train_spam_words = ' '.join(train_spam_df[train_spam_df.spam == True].text).split(' ')
train_non_spam_words = ' '.join(train_spam_df[train_spam_df.spam == False].text).split(' ')

common_words = set(train_spam_words).intersection(set(train_non_spam_words))

train_spam_bow = dict()
for w in common_words:
    train_spam_bow[w] = train_spam_words.count(w) / len(train_spam_words)

train_non_spam_bow = dict()
for w in common_words:
    train_non_spam_bow[w] = train_non_spam_words.count(w) / len(train_non_spam_words)

def predict_text(t, verbose=False):
    #if some word doesnt appear in either spam or non-spam BOW, disregard it
    valid_words = [w for w in t if w in train_spam_bow]

    #get the probabilities of each valid word showing up in spam and non-spam BOW
    spam_probs = [train_spam_bow[w] for w in valid_words]
    non_spam_probs = [train_non_spam_bow[w] for w in valid_words]

    #print probs if requested
    if verbose:
        data_df = pd.DataFrame()
        data_df['word'] = valid_words
        data_df['spam_prob'] = spam_probs
        data_df['non_spam_prob'] = non_spam_probs
        data_df['ratio'] = [s/n if n > 0 else np.inf for s,n in zip(spam_probs, non_spam_probs)]
        print(data_df)

    #calculate spam score as sum of logs for all probabilities
    spam_score = sum([np.log(p) for p in spam_probs]) + np.log(FRAC_SPAM_TEXTS)

    #calculate non-spam score as sum of logs for all probabilities
    non_spam_score = sum([np.log(p) for p in non_spam_probs]) + np.log(1-FRAC_SPAM_TEXTS)

    #if verbose, report the two scores
    if verbose:
        print('Spam Score: %s'%spam_score)
        print('Non-Spam Score: %s'%non_spam_score)

    #if spam score is higher, mark this as spam
    return (spam_score >= non_spam_score)


predict_text("sel ling $ M17 fit cheap on sc hmu".split(), verbose=True)

predict_text("anyone down to code a linear regression algorithm?".split(), verbose=True)
