

class SqlParser :
    method_type:str = None
    table = None

    def __init__(self, query : str):
        self._tokens = query.split(" ")
        self.method_type = self._tokens[0].upper()
        
        self.keys : list[str] = []
        self.keys_types : list[str] = []
        self.values : list[str] = []

        if self.method_type == "SELECT" :
            self._parse_select()
        elif self.method_type == "CREATE" : 
            self._parse_create_table()
        elif self.method_type == "INSERT":
            self._parse_insert()
        else:
            raise Exception("Invalid Method : ", self.method_type)


    def _parse_select(self): 
        """
        SELECT * FROM users;

        SELECT * FROM car;
        SELECT username,age FROM users;
        SELECT username FROM users;
        """
        self.table = self._tokens[-1]
        if self._tokens[1] != "*" : 
            self.keys = self._tokens[1].split(',')
        


    def _parse_insert(self) : 
        """
        INSERT INTO users (username,age,salary) VALUES ('user3',30,240.432);
        """
        self.table = self._tokens[2]
        self.keys = self._tokens[3][1:-1].split(',')
        self.values = self._tokens[-1][1:-1].split(',')


    def _parse_create_table(self) : 
        """
        CREATE TABLE car (name VARCHAR,created_date INT);
        """
        self.table = self._tokens[2]
        keys_and_values = " ".join(self._tokens[3:])[1:-1] # name VARCHAR,created_date INT -> ["name VARCHAR" , 'created_date INT']

        for field in keys_and_values.split(','):
            k,k_type = field.split(' ')
            self.keys.append(k)
            self.keys_types.append(k_type)


if __name__ == "__main__" : 
    # For Testing
    queries = [
        "CREATE TABLE users (username VARCHAR,age INT,salary FLOAT)",
        "CREATE TABLE car (name VARCHAR,created_date INT)",
 

        "INSERT INTO users (username,age,salary) VALUES ('user1',20,100.0)",
        "INSERT INTO users (username,age,salary) VALUES ('user2',30,240.432)",
        "INSERT INTO users (username,age,salary) VALUES ('user3',30,240.432)",
        "INSERT INTO car (name,created_date) VALUES ('BMW',2020)",
        "INSERT INTO car (name,created_date) VALUES ('Mercedes',2015)",


        "SELECT * FROM users",
        "SELECT * FROM car",
        "SELECT username,age FROM users",
        "SELECT username FROM users",
    ]

    for query in queries:
        parser = SqlParser(query)
        print(f"{query=}")
        print(f"{parser.table=}")
        print(f"{parser.keys=}")
        print(f"{parser.keys_types=}")
        print(f"{parser.values=}")
        print("-"*20)