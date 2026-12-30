# Microfilm reader zoom lens 19.1 to 44.4 mm, 20 to 47 times

- lens: US4750820A/example-1
- source: US4750820A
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
magnification: it enlarges the film 20 to 47 times. It has seven elements: three single lenses at
the front, then the stop and a group of four. By 3M.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d6 | d14 | F-number |
|---|---|---|---|
| 1 | 24.064 | 22.361 | 2.5 |
| 2 | 1 | 43.654 | 5.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.315 | 1.2 | 1.74950 / 35.0 |  |
| 2 | 12.368 | 5.34 | air |  |
| 3 | -35.608 | 1.2 | 1.74100 / 52.6 |  |
| 4 | 90.415 | 0.1 | air |  |
| 5 | 26.883 | 2.1 | 1.84666 / 23.8 |  |
| 6 | 347.656 | d6 | air |  |
| 7 | infinity | 1 | air | aperture stop |
| 8 | 50.004 | 2.55 | 1.83400 / 37.3 |  |
| 9 | -58.981 | 0.1 | air |  |
| 10 | 19.467 | 7.02 | 1.60729 / 59.5 |  |
| 11 | -26.243 | 8.42 | 1.80518 / 25.5 |  |
| 12 | 14.005 | 5.4 | air |  |
| 13 | 44.992 | 2.2 | 1.80420 / 46.5 |  |
| 14 | -45.909 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.1 | mm | 0.0764 | printed | text, "DISCLOSURE OF INVENTION" |
| f_2 | focal length | position 2 | 44.4 | mm | 0.178 | printed | text, "DISCLOSURE OF INVENTION" |

## Printed but not compared

- Tolerances of thickness, index, decentration and tilt of every element: see [text.md](../text.md).

## Notes

- The distances d14 to the film are not printed. They are calculated here: the place where parallel
  light meets.
- The table runs from the side of the screen to the film. The patent sends the light on through a
  rotating prism and a collimating doublet that it does not describe, so the lens is given here with
  the screen far away. The printed magnifications (20 and 47) times the focal lengths (44.4 and 19.1
  mm) give about 898 mm, the distance or focal length of that part.
- The air space of 5.34 mm after surface 2 is missing in the table of the description. It is taken
  from the table of claim 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
