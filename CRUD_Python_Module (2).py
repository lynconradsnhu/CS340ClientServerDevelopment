# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        # USER = 'aacuser' 
        # PASS = '1234' 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (username,password,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 
      
    # Create ( C in CRUD ) 
    def create(self, data):
        if data is not None: 
            try: 
                result = self.database.animals.insert_one(data)  # data should be dictionary 
                return result.acknowledged
            except Exception:
                return false
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 

    # Read ( R in CRUD )
    def read(self, query):
        try:
            mongoCursor = self.collection.find(query) #retrieve the stream of documents from mongo
            results = [doc for doc in mongoCursor] #iterate through mongo cursor and obtain list
            return results
        except Exception:
            return [] #otherwise return nothing
        
    def read_rescue_type(self, rescue_type):
        if rescue_type is None:
            return self.read({}) 
    
        if rescue_type == "Water Rescue":
            return self.read({
                "breed": {"$in": ["Labrador Retriever Mix", "Chesapeake Bay Retriever", "Newfoundland"]}, 
                "sex_upon_outcome": "Intact Female",
                "age_upon_outcome_in_weeks": { "$gte": 26, "$lte": 156 },
                "animal_type": "Dog"
            })
        elif rescue_type == "Mountain or Wilderness Rescue":
            return self.read({
                "breed": {"$in": ["German Shepherd", "Alaskan Malamute", "Old English Sheepdog", "Siberian Husky", "Rottweiler"]}, 
                "sex_upon_outcome": "Intact Male",
                "age_upon_outcome_in_weeks": { "$gte": 26, "$lte": 156 },
                "animal_type": "Dog"
            })
        elif rescue_type == "Disaster or Individual Tracking":
            return self.read({
                "breed": {"$in": ["Doberman Pinscher", "German Shepherd", "Golden Retriever", "Bloodhound", "Rottweiler"]}, 
                "sex_upon_outcome": "Intact Male",
                "age_upon_outcome_in_weeks": { "$gte": 26, "$lte": 300 },
                "animal_type": "Dog"
            })
        else: 
            return self.read({}) # otherwise return everything
        
    # Update (U in CRUD)
    def update(self, query, records, multiple=False):
        try:
            if multiple:
                result = self.collection.update_many(query, { "$set": records })
            else:
                result = self.collection.update_one(query, { "$set": records })

            return result.modified_count
        except Exception:
            return 0
        
    # Delete (D in CRUD)
    def delete(self, query, multiple=False):
        try:
            if multiple:
                result = self.collection.delete_many(query)
            else:
                result = self.collection.delete_one(query)
            
            return result.deleted_count
        except Exception:
            return 0       