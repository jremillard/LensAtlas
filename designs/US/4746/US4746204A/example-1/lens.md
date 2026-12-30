# Microfilm reader zoom lens 27.7 to 62.8 mm, 14 to 32 times

- lens: US4746204A/example-1
- source: US4746204A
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
magnification: it enlarges the film 14 to 32 times. It has seven elements: three single lenses at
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
| 1 | 27.592 | 37.209 | 3.7 |
| 2 | 1 | 64.331 | 8.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -868.22 | 1.3 | 1.83400 / 37.3 |  |
| 2 | 17.797 | 1.42 | air |  |
| 3 | -43.933 | 1.2 | 1.83400 / 37.3 |  |
| 4 | -153.369 | 1.8 | air |  |
| 5 | 33.187 | 2.21 | 1.78470 / 26.1 |  |
| 6 | -112.047 | d6 | air |  |
| 7 | infinity | 1 | air | aperture stop |
| 8 | 57.411 | 2.55 | 1.74100 / 52.6 |  |
| 9 | -79.23 | 0.1 | air |  |
| 10 | 19.688 | 8.2 | 1.48749 / 70.4 |  |
| 11 | -28.261 | 6.28 | 1.67270 / 32.2 |  |
| 12 | 17.217 | 2.56 | air |  |
| 13 | 162.895 | 2 | 1.77250 / 49.6 |  |
| 14 | -40.416 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.7 | mm | 0.111 | printed | text, "DISCLOSURE OF INVENTION" |
| f_2 | focal length | position 2 | 62.8 | mm | 0.251 | printed | text, "DISCLOSURE OF INVENTION" |

## Printed but not compared

- Tolerances of thickness, index, decentration and tilt of every element: see [text.md](../text.md).

## Notes

- The distances d14 to the film are not printed. They are calculated here: the place where parallel
  light meets.
- The table runs from the side of the screen to the film. The patent sends the light on through a
  rotating prism and a collimating doublet that it does not describe, so the lens is given here with
  the screen far away. The printed magnifications (14 and 32) times the focal lengths (62.8 and 27.7
  mm) give about 886 mm, the distance or focal length of that part.
- Both tables print the thickness of the last element, after surface 13, as 12.0 mm. It is read here
  as 2.0 mm. With 12.0 the focal lengths are 28.56 and 61.14 mm, 3 % off the printed 27.7 and 62.8.
  No other single number brings both right. The focal lengths allow about 1 to 3 mm, and the sister
  lens in US4743102A has 1.80 mm there.
- The table was read by an AI from the text of the patent and traced before it was taken.
