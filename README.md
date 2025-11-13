# normal-distribution---desmos-colors
creates a normal distribution using only random numbers. Can output as a python list, as a desmos function (in procent and in intengers) and as a color gradient

## How does it work?

So, imagine a lot of balls falling on ladder, where every ball has equal chance to fall on stair to the left or on stair on the right

<img width=50% height=50% alt="image" src="https://github.com/user-attachments/assets/5ab5ade4-2e18-4f4c-996b-eeef1fa6d621" />

I think you already know the result - in the slot in the middle will be the most balls, and the count gets smaller, farther you go from the middle

<img width=50% height=50% alt="image" src="https://github.com/user-attachments/assets/9a5b1de8-c38a-41c4-b92c-abde7aab7d5f" />

This is exactly how normal distribution works. It's everywhere - in people IQ, in cost for tomatoes, in what year people watched the film - it is everywhere.

<img width=50% height=50% alt="image" src="https://github.com/user-attachments/assets/293e7227-9ec6-435f-9b2c-713362c39f43" />

## How does the program work?

You input:
- how many choices to give to the ball (2^input)
- how many balls to send
- mode

## Program modes

### Desmos intengers

print 1 for this mode.<br>
translates program into graph with the values y<br>
just copy-paste this big formula into desmos<br>
<img width=70% height=70% alt="image" src="https://github.com/user-attachments/assets/59959c35-7e5e-42d8-8a3d-faff06e81218" />

**⚠WARNING⚠**

If the fomula is too large, python may add "\n" symbols (new line symbol)<br>
You should remove them manually

---

And now, we have this!<br>
<img width=70% height=70% alt="image" src="https://github.com/user-attachments/assets/4c7fed0d-d4f9-497e-b252-940dfd3c88b4" />

But there is a problem - sometimes the graph will be to tall to normally perceive<br>
So there comes...

## Desmos procent

print 2 for this mode.<br>
translates program into graph with the procent of the values with y<br>
Now, it will be much easier to persive<br>
<img width=70% height=70% alt="image" src="https://github.com/user-attachments/assets/74266035-2a61-495e-b218-00288ae9a3bb" />

Here are those 2 modes hand by hand<br>
<img width=70% height=70% alt="image" src="https://github.com/user-attachments/assets/b5f4eaea-fbec-4cc1-ad92-f4a58a0873a8" />

## Also don't forget, that it's always random!

<img width=70% height=70% alt="image" src="https://github.com/user-attachments/assets/85c96521-1e1a-41cd-b454-92e5492b3f39" />

And here comes my favorite mode...<br>
## Color mode

print 3 for this mode.<br>
translates program into console symbol color gradient<br>

Now, after you enter 3, you will be met with a choice of color and the a fade<br>
Here are all color ids<br>
<img width=25% height=25% alt="image" src="https://github.com/user-attachments/assets/a4e02c91-a218-41f0-8557-0eaebfc918c7" />

For example, if we enter "r" and then "y", we'll be met with this gradient:<br>
<img width=35% height=35% alt="image" src="https://github.com/user-attachments/assets/ac4bc358-9a8f-43e5-856c-abf59e8f5d12" />

But you can also enter "a" for all the colors in the list...<br>
And this.. is my favotite.<br>

<img width=30% height=30% alt="image" src="https://github.com/user-attachments/assets/5f13a24f-734f-44ff-a5bb-46c7f3ce5ce7" />

It will output all combinations of the colors in the `d_color` list.
