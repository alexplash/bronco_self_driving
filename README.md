Project: Conversational Log File Analysis
1. Objective -- The primary goal of this project is to develop a system that can parse and analyze a large, time-series text log file (.txt) and answer complex questions posed in plain, natural English and return natural language responses augmented with data to support the claims. 

3. The Data Source -- The input for this system is a simulated sensor log from a self-driving car's object detection camera, named `vehicle_camera_log.txt`.

4. The Challenge: Answering Natural Language Questions -- Here are some sample questions that the perfect system should be able to answer accurately:

   - "Give me all the times when I see a dog and a cat."
   
   - "Give me all the intervals where you see the pattern: (dog, no cat) to (cat, no dog), back to (dog, no cat)."
   
   - "Give me the longest time between consecutive police car sightings."
   
   - Time-Windowed Aggregation (Rolling Average): "Give me the 1-hour rolling average of the number of plastic bags seen on the road."

   - "In what proportion of frames do I see people or animals?"






