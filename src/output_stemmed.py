import pickle

# print the stemmed resume
resume_stemmed = pickle.load(open('../assets/resume_stemmed.p', 'rb'))
print('Stemmed Resume')
print(resume_stemmed)
