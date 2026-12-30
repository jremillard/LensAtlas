# Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 4

- lens: US4256381A/table-iii
- source: US4256381A
- example: TABLE III in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.6 to 87
- f_number: 2.9 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 28.6 to 87 mm at f/2.9 to 4. The table gives 4 positions.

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
| 1 | 28.6 | 2.9 | 0.84 | 13.3 | 17.2 | 41.48637 |
| 2 | 40 | 3.2 | 10.32 | 9.14 | 11.89 | 46.66691 |
| 3 | 55 | 3.5 | 18.36 | 5.95 | 7.03 | 51.45095 |
| 4 | 87 | 4 | 28.7 | 1.78 | 0.86 | 57.41679 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 367.16 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 53.15 | 1.8 | air |  |
| 3 | 54.36 | 8.9 | 1.7 / 47.8 | element 2 |
| 4 | -220.65 | 0.15 | air |  |
| 5 | 46.3 | 4 | 1.834 / 37.3 | element 3 |
| 6 | 83.28 | d6 | air |  |
| 7 | 59.28 | 2 | 1.805 / 25.5 | element 4 |
| 8 | 16.09 | 5.04 | air |  |
| 9 | -59.8 | 2 | 1.609 / 59.2 | element 5 |
| 10 | 28.34 | 0.5 | air |  |
| 11 | 23.44 | 8 | 1.699 / 30.1 | element 6 |
| 12 | -17.37 | 1.5 | 1.804 / 46.5 | element 7 |
| 13 | 110.83 | d13 | air |  |
| 14 | infinity | 1.3 | air | stop |
| 15 | 63.48 | 2 | 1.834 / 37.3 | element 8 |
| 16 | -659.47 | d16 | air |  |
| 17 | 32.68 | 4.79 | 1.661 / 57 | element 9 |
| 18 | -42.95 | 0.6 | air |  |
| 19 | -29.12 | 12.32 | 1.593 / 35.5 | element 10 |
| 20 | 43.26 | 3.27 | air |  |
| 21 | -229.66 | 3.8 | 1.543 / 46.9 | element 11 |
| 22 | -29.26 | 0.2 | air |  |
| 23 | 57.54 | 7.65 | 1.517 / 52.2 | element 12 |
| 24 | -24.09 | 1.54 | air |  |
| 25 | -21.66 | 1.8 | 1.847 / 23.8 | element 13 |
| 26 | -68.41 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.6 | mm | 0.37 | printed | TABLE III in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.52 | printed | TABLE III in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.71 | printed | TABLE III in text.md |
| f_4 | focal length | position 4 | 87 | mm | 1.13 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image distances 42.3, 47.8, 53, 60.3 mm. The table gives 41.5, 46.7, 51.5,
  57.4 mm. The paraxial values are used here.
- The focal length of the second position is printed as 48.0; the table gives 39.7. The other tables
  have 40.0 there, so it is a misprint and 40.0 is used.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The printed image distances belong to a near object. The patent says that the lenses of tables I
  to III are focused at a magnification of 1:50 there. That makes the image distance longer by about
  f/50, which explains most of the difference: 42.1, 47.5, 52.5 and 59.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
