# Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 3.9

- lens: US4256381A/table-i
- source: US4256381A
- example: TABLE I in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.6 to 87
- f_number: 2.9 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 28.6 to 87 mm at f/2.9 to 3.9. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d16 | d26 |
|---|---|---|---|---|---|---|
| 1 | 28.6 | 2.9 | 0.8 | 15.3 | 14.7 | 43.17781 |
| 2 | 40 | 3.2 | 10.4 | 10.4 | 10.3 | 47.77969 |
| 3 | 55 | 3.5 | 18.6 | 6.5 | 6 | 51.99131 |
| 4 | 87 | 3.9 | 29.2 | 1 | 0.8 | 57.09159 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 878.67 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 53 | 1.8 | air |  |
| 3 | 54.94 | 8.7 | 1.786 / 43.9 | element 2 |
| 4 | -295.19 | 0.15 | air |  |
| 5 | 49.87 | 4.3 | 1.835 / 43 | element 3 |
| 6 | 100.18 | d6 | air |  |
| 7 | 83.91 | 2 | 1.85 / 32.2 | element 4 |
| 8 | 17.34 | 4.8 | air |  |
| 9 | -116.1 | 2 | 1.835 / 43 | element 5 |
| 10 | 33.18 | 0.2 | air |  |
| 11 | 25.25 | 11.54 | 1.728 / 28.3 | element 6 |
| 12 | -17.23 | 1.5 | 1.835 / 43 | element 7 |
| 13 | -826.07 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 55.92 | 2.23 | 1.667 / 48.3 | element 8 |
| 16 | 1165.66 | d16 | air |  |
| 17 | 28.44 | 4.79 | 1.613 / 58.6 | element 9 |
| 18 | -41.59 | 0.79 | air |  |
| 19 | -28.11 | 12 | 1.593 / 35.5 | element 10 |
| 20 | 38.61 | 2.68 | air |  |
| 21 | -145.85 | 3 | 1.835 / 43 | element 11 |
| 22 | -31.12 | 0.2 | air |  |
| 23 | 51.53 | 5.97 | 1.573 / 42.6 | element 12 |
| 24 | -23.68 | 0.99 | air |  |
| 25 | -21.43 | 1.6 | 1.805 / 25.5 | element 13 |
| 26 | -993.13 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.37 | printed | TABLE I in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.52 | printed | TABLE I in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.71 | printed | TABLE I in text.md |
| f_4 | focal length | position 4 | 87 | mm | 1.13 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image distances 43.6, 48.5, 53.1, 58.9 mm. The table gives 43.2, 47.8, 52.0,
  57.1 mm. The paraxial values are used here.
- The radius of surface S24 is printed as 21.43. Used here: -21.43. Table II has -20.86 there, and
  with the minus sign all four focal lengths fit.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The printed image distances belong to a near object. The patent says that the lenses of tables I
  to III are focused at a magnification of 1:50 there. That makes the image distance longer by about
  f/50, which explains the difference: 43.8, 48.6, 53.1 and 58.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
