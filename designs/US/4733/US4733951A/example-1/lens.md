# Microfilm reader zoom lens 62.9 to 132.9 mm, 6.5 to 14 times

- lens: US4733951A/example-1
- source: US4733951A
- example: the only table (description and claim 1)
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for reading and printing microfilm. It replaces a box of lenses with fixed
magnification: it enlarges the film 6.5 to 14 times. It has eight elements, three of them cemented
pairs, and works like a telephoto lens. The stop lies in front of the lens. By 3M.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it. The text says that it lies in
  front of the lens, without a distance.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d8 | d13 | F-number |
|---|---|---|---|
| 1 | 17.336 | 4.055 | 8.3 |
| 2 | 4.075 | 47.293 | 17.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.146 | 7.6 | 1.69350 / 53.3 |  |
| 2 | -21.208 | 1.5 | 1.78590 / 43.9 |  |
| 3 | 28.652 | 16.75 | air |  |
| 4 | -216.043 | 6.8 | 1.48749 / 70.4 |  |
| 5 | -13.501 | 2 | 1.83500 / 43.0 |  |
| 6 | -33.758 | 0.2 | air |  |
| 7 | 27.871 | 4.9 | 1.48749 / 70.4 |  |
| 8 | -354.527 | d8 | air |  |
| 9 | -65.515 | 2.3 | 1.77250 / 49.6 |  |
| 10 | 28.767 | 4.48 | 1.78470 / 26.1 |  |
| 11 | -312.853 | 2.3 | air |  |
| 12 | -29.315 | 2.5 | 1.64000 / 60.2 |  |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 62.9 | mm | 0.252 | printed | text, "DISCLOSURE OF INVENTION" |
| f_2 | focal length | position 2 | 132.9 | mm | 0.532 | printed | text, "DISCLOSURE OF INVENTION" |

## Printed but not compared

- Tolerances of thickness, index, decentration and tilt of every element: see [text.md](../text.md).

## Notes

- The distances d13 to the film are not printed. They are calculated here: the place where parallel
  light meets.
- The table runs from the side of the screen to the film. The patent sends the light on through a
  rotating prism and a collimating doublet that it does not describe, so the lens is given here with
  the screen far away. The printed magnifications (6.5 and 14) times the focal lengths (132.9 and
  62.9 mm) give about 881 mm, the distance or focal length of that part.
- The table was read by an AI from the text of the patent and traced before it was taken.
