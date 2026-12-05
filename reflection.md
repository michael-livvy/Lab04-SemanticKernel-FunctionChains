# Lab 4 Reflection – Smart Travel Budget Planner

**Student:** Olivia Michael  
**Course:** B.Sc. Data Science – Third Year

1. **Why did I select this application?**  
   I selected a travel budget planner because it is a practical example of data cleaning, calculations and automated reporting.

2. **What is the role of Semantic Kernel?**  
   It creates the Kernel, registers native Python plugin functions and invokes them through its function invocation API.

3. **What functions did I develop, and how are they connected?**  
   I developed loading, validation, budget calculation and report generation. Each stage receives the previous stage's output.

4. **How does the service wrapper manage execution?**  
   It invokes each registered function through `kernel.invoke`, supplies arguments and controls the order.

5. **How does function chaining improve automation?**  
   It removes manual copying between steps and makes the workflow repeatable.

6. **What challenges did I encounter, and how did I resolve them?**  
   [Personalize this answer. Mention the actual installation/dependency warning or debugging issue you encountered and explain what you did. Keep only what genuinely happened.]

7. **How could I extend the application?**  
   I could add historical expense data, forecasting, anomaly detection, currency conversion and interactive visualizations.

**Before submission:** Review this reflection and edit it so it accurately represents your own work and experience.
