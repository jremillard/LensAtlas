# Zoom lens, 17 elements, 18.599 to 193.962 mm, f/3.61 to 5.77

- lens: US7457049B2/table-4
- source: US7457049B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.599 to 193.962
- f_number: 3.61 to 5.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "High magnification zoom lens". It has 17
elements and 3 aspheric surfaces. The focal length is 18.599 to 193.962 mm at f/3.61 to 5.77. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d22 | d31 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 18.599 | 3.61 | 2.515 | 26.99 | 7.716 | 34.4 | 2.11655 |
| 2 | 60.058 | 5.4 | 30.107 | 10.923 | 2.772 | 61.69 | 2.12468 |
| 3 | 193.962 | 5.77 | 56.056 | 1 | 1.6 | 76.538 | 2.12611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.514 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 63.226 | 7.1 | 1.49700 / 81.6 | element 2 |
| 3 | 2650.078 | 0.1 | air |  |
| 4 | 63.216 | 5.35 | 1.72916 / 54.7 | element 3 |
| 5 | 208.604 | d5 | air |  |
| 6 | 156.037 | 0.02 | 1.53610 / 41.2 | element 4, asphere |
| 7 | 83.049 | 1 | 1.83500 / 43 | element 5 |
| 8 | 14.093 | 6.62 | air |  |
| 9 | -31.291 | 1 | 1.80420 / 46.5 | element 6 |
| 10 | 45.045 | 0.1 | air |  |
| 11 | 32.289 | 4.91 | 1.84666 / 23.8 | element 7 |
| 12 | -32.289 | 1.29 | air |  |
| 13 | -19.978 | 1 | 1.77250 / 49.6 | element 8 |
| 14 | -53.299 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 37.477 | 0.2 | 1.53610 / 41.2 | element 9, asphere |
| 17 | 46.674 | 3.27 | 1.49700 / 81.6 | element 10 |
| 18 | -77.808 | 0.1 | air |  |
| 19 | 21.948 | 5.41 | 1.48749 / 70.4 | element 11 |
| 20 | -29.775 | 0.67 | air |  |
| 21 | -28.540 | 1 | 1.83400 / 37.3 | element 12 |
| 22 | 63.945 | d22 | air |  |
| 23 | 40.092 | 0.03 | 1.53610 / 41.2 | element 13, asphere |
| 24 | 49.878 | 3.94 | 1.54072 / 47.2 | element 14 |
| 25 | -36.201 | 0.1 | air |  |
| 26 | 84.390 | 3.04 | 1.51742 / 52.2 | element 15 |
| 27 | -63.425 | 0.56 | air |  |
| 28 | -163.676 | 1 | 1.83400 / 37.3 | element 16 |
| 29 | 24.273 | 1.76 | air |  |
| 30 | 329.972 | 3.34 | 1.51680 / 64.2 | element 17 |
| 31 | -37.663 | d31 | air |  |
| 32 | 4.00 | 1.5168 | air |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 1.88758E-05 | -4.5167E-08 | 1.61416E-10 | -1.44849E-13 |
| 16 | -1 | 2.92148E-06 | -1.27437E-07 | 2.17029E-09 | -1.22897E-11 |
| 23 | -1 | -2.85933E-05 | 3.00245E-08 | 1.02213E-11 | -9.76324E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.599 | mm | 0.0744 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 60.058 | mm | 0.24 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 193.962 | mm | 0.776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
