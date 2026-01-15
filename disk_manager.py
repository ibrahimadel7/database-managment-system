import pickle

class Diskmanager:
    def read (self,database):
        file=open(f'database_list/{database}.pkl','rb' )
        db_data=pickle.load(file)
        file.close()
        return db_data
    def write(self,database,data):
        file=open(f'database_list/{database}.pkl','wb')
        pickle.dump(data,file)
        file.close()