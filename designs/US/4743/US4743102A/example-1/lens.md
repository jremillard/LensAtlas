# Microfilm reader zoom lens 36.7 to 73.4 mm, 12 to 24 times

- lens: US4743102A/example-1
- source: US4743102A
- example: the only table (description and claim 1)
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reading and printing microfilm. It replaces a box of lenses with fixed
magnification: it enlarges the film 12 to 24 times. It has seven elements in two groups, with one
cemented pair. By 3M.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d6 | d13 | F-number |
|---|---|---|---|
| 1 | 27.896 | 46.409 | 4.6 |
| 2 | 2 | 72.403 | 9.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.628 | 1.2 | 1.83400 / 37.3 |  |
| 2 | 24.806 | 0.98 | air |  |
| 3 | -64.012 | 1.2 | 1.83400 / 37.3 |  |
| 4 | -297.992 | 2.55 | air |  |
| 5 | 43.005 | 2.1 | 1.74077 / 27.8 |  |
| 6 | -69.773 | d6 | air |  |
| 7 | 97.97 | 2.2 | 1.77250 / 49.6 |  |
| 8 | -76.2 | 0.11 | air |  |
| 9 | 19.253 | 7.99 | 1.48749 / 70.4 |  |
| 10 | -29.94 | 6.9 | 1.64769 / 33.8 |  |
| 11 | 17.797 | 1.26 | air |  |
| 12 | 691.83 | 1.8 | 1.77250 / 49.6 |  |
| 13 | -45.909 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.7 | mm | 0.147 | printed | text, "DISCLOSURE OF INVENTION" |
| f_2 | focal length | position 2 | 73.4 | mm | 0.294 | printed | text, "DISCLOSURE OF INVENTION" |

## Printed but not compared

- Tolerances of thickness, index, decentration and tilt of every element: see [text.md](../text.md).

## Notes

- The distances d13 to the film are not printed. They are calculated here: the place where parallel
  light meets.
- The table runs from the side of the screen to the film. The patent sends the light on through a
  rotating prism and a collimating doublet that it does not describe, so the lens is given here with
  the screen far away. The printed magnifications (12 and 24) times the focal lengths (73.4 and 36.7
  mm) give about 881 mm, the distance or focal length of that part.
- Both tables print the index 1.64769 in the row of surface 11. It belongs to element 22, between
  surfaces 10 and 11, which has no index of its own; with it the focal lengths agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
