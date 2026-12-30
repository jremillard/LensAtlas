# Zoom lens, 13 elements, 25.5 to 124 mm, f/3.6 to 4.7

- lens: US4256381A/table-v
- source: US4256381A
- example: TABLE V in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 124
- f_number: 3.6 to 4.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 25.5 to 124 mm at f/3.6 to 4.7. The table gives 4 positions.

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

| position | focal length | F-number | d6 | d13 | d18 | d25 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.6 | 1 | 28.636 | 27.353 | 39.65071 |
| 2 | 40 | 4 | 12.482 | 16.261 | 13.378 | 53.63362 |
| 3 | 85 | 4.6 | 37.39 | 5.983 | 2.061 | 64.90949 |
| 4 | 124 | 4.7 | 47.59 | 0.874 | 0.7 | 66.35732 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.45 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 56.72 | 0.41 | air |  |
| 3 | 56.53 | 12.6 | 1.487 / 70.4 | element 2 |
| 4 | -605.21 | 0.1 | air |  |
| 5 | 54.35 | 6.9 | 1.834 / 37.3 | element 3 |
| 6 | 151.66 | d6 | air |  |
| 7 | 95.83 | 1.5 | 1.834 / 37.3 | element 4 |
| 8 | 14.79 | 7.53 | air |  |
| 9 | -65.44 | 2 | 1.835 / 63 | element 5 |
| 10 | 42.84 | 0.2 | air |  |
| 11 | 27.06 | 15.72 | 1.741 / 27.8 | element 6 |
| 12 | -26.96 | 1.53 | 1.773 / 49.6 | element 7 |
| 13 | -508.18 | d13 | air |  |
| 14 | infinity | 2.05 | air | stop |
| 15 | 33.47 | 1.5 | 1.847 / 23.8 | element 8 |
| 16 | 25.18 | 2.66 | air |  |
| 17 | 32.36 | 4.55 | 1.487 / 70.4 | element 9 |
| 18 | -58.18 | d18 | air |  |
| 19 | 38.94 | 6 | 1.564 / 60.8 | element 10 |
| 20 | 1862.11 | 10.93 | air |  |
| 21 | 94.6 | 2 | 1.85 / 32.2 | element 11 |
| 22 | 22.04 | 11.5 | 1.471 / 67.3 | element 12 |
| 23 | -25.15 | 1.94 | air |  |
| 24 | -21.83 | 2 | 1.62 / 60.3 | element 13 |
| 25 | -47.4 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.33 | printed | TABLE V in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.52 | printed | TABLE V in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.1 | printed | TABLE V in text.md |
| f_4 | focal length | position 4 | 124 | mm | 1.61 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image distances 40, 44.6, 67.1, 69.3 mm. The table gives 39.7, 53.6, 64.9,
  66.4 mm. The paraxial values are used here.
- At 40 mm the printed image distance 44.6 does not fit the printed overall length 198.3 either; the
  table gives 53.6.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The other printed image distances are longer than those of the table by about f/40. So they belong
  to a lens focused at a magnification of 1:40, which the text states for tables IV and VI. At 40 mm
  this gives 54.6, so the printed 44.6 is a misprint.
- The Abbe number 63.0 of element 5 (index 1.835) is probably a misprint for 43.0, as in table VI.
  It is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
