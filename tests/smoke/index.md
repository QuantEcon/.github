---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---

# quantecon environment test

This page is built with the `quantecon` environment. It runs a code cell, draws a figure and uses the
exercise and proof directives, so a build without warnings shows that the environment can build a lecture.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 200)
fig, ax = plt.subplots()
ax.plot(x, np.sin(x))
plt.show()
```

```{prf:theorem} Pythagoras
:label: smoke-theorem

For a right-angled triangle with legs $a$ and $b$ and hypotenuse $c$, $a^2 + b^2 = c^2$.
```

```{exercise}
:label: smoke-exercise

Plot $\cos(x)$ on the same axes.
```

```{solution} smoke-exercise
:class: dropdown

Add `ax.plot(x, np.cos(x))` before `plt.show()`.
```
