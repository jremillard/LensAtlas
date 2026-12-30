# Zoom lens, 9 elements, 82 to 234 mm, f/4.6 to 5.8

- lens: US5786944A/embodiment-14
- source: US5786944A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 234
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 82 to 234 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 6.334 | 11.827 | 28.745846 |
| 2 | 138 | 5.5 | not given | 29.731 | 5.615 | 39.48751 |
| 3 | 234 | 5.8 | not given | 33.915 | 1 | 78.568544 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.589 | 6.12 | 1.834 / 37.05 | element 1 |
| 2 | 139.887 | 1.5 | air |  |
| 3 | 32.987 | 8.63 | 1.48749 / 70.44 | element 2 |
| 4 | 144.8 | 1.3 | 1.84666 / 23.82 | element 3 |
| 5 | 31.525 | d5 | air |  |
| 6 | infinity | 1.7 | air |  |
| 7 | -25.236 | 0.9 | 1.805 / 40.97 | element 4, asphere |
| 8 | 84.973 | 0.84 | air |  |
| 9 | infinity | 3.24 | air |  |
| 10 | -408.893 | 3.2 | 1.48749 / 70.44 | element 5 |
| 11 | -16.423 | 0.1 | air |  |
| 12 | 68.284 | 3.33 | 1.48749 / 70.44 | element 6 |
| 13 | -20.411 | 0.1 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -472.567 | 0.8 | 1.7725 / 49.77 | element 7, asphere |
| 16 | 20.582 | 1.72 | air |  |
| 17 | -146.639 | 0.8 | 1.7545 / 51.57 | element 8 |
| 18 | 32.46 | 0.1 | air | asphere |
| 19 | 57.832 | 2 | 1.7985 / 22.6 | element 9 |
| 20 | -59.876 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -6.0523E-05 | -3.9512E-07 | 5.9832E-09 | -4.4617E-11 | 4.435E-14 |
| 15 | 0 | -1.3498E-04 | 7.9659E-07 | -9.1736E-09 | 8.9663E-11 | -5.1932E-13 |
| 18 | 0 | -1.4838E-04 | 7.0475E-07 | -7.681E-09 | 5.9949E-11 | -3.9824E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 138 | mm | 0.552 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table marks two rows as "Stop", surfaces 6 and 14. Surface 14 is taken: with it the oblique
  beams at the short end are sharper, about ten times or more.
