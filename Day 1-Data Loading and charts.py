#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")


# In[2]:


df=pd.read_csv("C:\\Users\Dell\\Downloads\\heart.csv")


# In[3]:


df.head()


# In[4]:


df.shape


# In[5]:


df.head()


# In[6]:


df.info()


# In[7]:


df.describe()


# In[8]:


df.isnull().sum()


# In[11]:


sns.histplot(df["age"])
plt.title("age count")
plt.xlabel("age")
plt.ylabel("count")


# In[10]:


plt.figure(figsize=(8,5))
sns.boxplot(data=df,x="target",y="thalach")
plt.title("max heart rate vs disease")
plt.xlabel("heart disease(0=no, 1=yes)")
plt.ylabel("max heart rate")
plt.show()


# In[64]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")


# In[65]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive.zip")


# In[66]:


df.head()


# In[67]:


df.shape


# In[68]:


df.info()


# In[69]:


df.describe()


# In[70]:


df.isnull().sum()


# In[ ]:





# In[71]:


import seaborn as sns
import matplotlib.pyplot as plt

sns.countplot(x="sentiment", data=df)

plt.title("Movie Review - Positive and Negative")
plt.xlabel("Sentiment")
plt.ylabel("Review Count")

plt.show()


# In[72]:


import seaborn as sns
import matplotlib.pyplot as plt

sns.countplot(x="sentiment", data=df,
              order=["negative", "positive"])

plt.title("Movie Review Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Review Count")

plt.show()


# In[73]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# In[74]:


data = {
    "sentiment": [
        "Positive", "Positive", "Positive",
        "Positive", "Negative", "Negative"
    ]
}


# In[75]:


sns.countplot(x="sentiment", data=df)

plt.title("Movie Reviews")
plt.xlabel("Review Type")
plt.ylabel("Count")

plt.show()
df = pd.DataFrame(data)


# In[76]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# In[77]:


data = {
    "Review": ["Positive", "Positive", "Positive",
               "Negative", "Negative", "Negative"],
    "Rating": [5, 4, 5, 2, 1, 3]
}


# In[78]:


df = pd.DataFrame(data)


# In[79]:


sns.boxplot(x="Review", y="Rating", data=df)

plt.title("Movie Reviews Box Plot")
plt.xlabel("Review Type")
plt.ylabel("Movie Rating")

plt.show()


# In[94]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# In[ ]:


sns.boxplot(x="sentiment", y="review_length", data=df)

plt.title("Movie Reviews length comparison")
plt.xlabel("Review Type")
plt.ylabel("Movie Rating")g

plt.show()


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




