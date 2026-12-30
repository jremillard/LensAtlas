# Zoom lens, 16 elements, 25.5 to 124 mm, f/3.4 to 4.6

- lens: US4256381A/table-iv
- source: US4256381A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 124
- f_number: 3.4 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 25.5 to 124 mm at f/3.4 to 4.6. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d14 | d19 | d29 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.4 | 1 | 17.58 | 26.54 | 39.32791 |
| 2 | 40 | 4.1 | 9.53 | 11.05 | 13.26 | 51.30488 |
| 3 | 85 | 4.2 | 28.96 | 5.68 | 1.44 | 54.53269 |
| 4 | 124 | 4.6 | 34.31 | 1.25 | 1.53 | 58.62938 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.67 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 45.42 | 0.03 | air |  |
| 3 | 45.12 | 13.33 | 1.487 / 70.4 | element 2 |
| 4 | -417.52 | 0.1 | air |  |
| 5 | 43.91 | 6.94 | 1.868 / 41.2 | element 3 |
| 6 | 143.05 | d6 | air |  |
| 7 | 99.5 | 2 | 1.86 / 22.8 | element 4 |
| 8 | -85.74 | 1.5 | 1.856 / 40 | element 5 |
| 9 | 12.47 | 5.26 | air |  |
| 10 | -41.14 | 2 | 1.847 / 44.5 | element 6 |
| 11 | 36.97 | 0.2 | air |  |
| 12 | 23.01 | 6.81 | 1.711 / 26.7 | element 7 |
| 13 | -13.81 | 2 | 1.836 / 31.1 | element 8 |
| 14 | -91.05 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 29.03 | 1.63 | 1.847 / 23.8 | element 9 |
| 17 | 23.58 | 3.32 | air |  |
| 18 | 38.96 | 4.55 | 1.487 / 70.4 | element 10 |
| 19 | -40.98 | d19 | air |  |
| 20 | 39.92 | 6 | 1.487 / 70.4 | element 11 |
| 21 | -109.09 | 0.5 | air |  |
| 22 | 32.42 | 8.48 | 1.465 / 65.8 | element 12 |
| 23 | -173.96 | 2 | 1.6 / 38.4 | element 13 |
| 24 | 29.36 | 1.86 | air |  |
| 25 | 54.84 | 2.05 | 1.835 / 63 | element 14 |
| 26 | 19.8 | 11.48 | 1.465 / 65.8 | element 15 |
| 27 | -20.07 | 0.79 | air |  |
| 28 | -18.95 | 2.5 | 1.835 / 63 | element 16 |
| 29 | -34.13 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.33 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.52 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.1 | printed | TABLE IV in text.md |
| f_4 | focal length | position 4 | 124 | mm | 1.61 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image distances 39, 51, 54.5, 59 mm. The table gives 39.3, 51.3, 54.5, 58.6
  mm. The paraxial values are used here.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
