# Zoom lens, 11 elements, 2.6 to 15.61 mm, f/1.5 to 3.95

- lens: US9696525B2/table-1
- source: US9696525B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.6 to 15.61
- f_number: 1.5 to 3.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 2.6 to 15.61 mm
at f/1.5 to 3.95. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d10 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 2.6 | 1.5 | 0.65 | 35.86 | 1.43 | 5.09 | 1.00676 |
| 2 | 9.37 | 2.7 | 20.37 | 7.37 | 11.38 | 3.91 | 1.00045 |
| 3 | 15.61 | 3.95 | 17.33 | 1.64 | 20.77 | 3.29 | 0.99734 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.228 | 3.9 | 1.69680 / 55.5 | element 1 |
| 2 | 53.229 | d2 | air |  |
| 3 | 27.502 | 0.8 | 2.00100 / 29.1 | element 2 |
| 4 | 10.716 | 5.8 | air |  |
| 5 | 52.184 | 0.7 | 1.88300 / 40.8 | element 3 |
| 6 | 11.629 | 4.88 | air |  |
| 7 | -23.408 | 0.7 | 1.59522 / 67.7 | element 4 |
| 8 | 31.045 | 0.56 | air |  |
| 9 | 26.34 | 3.8 | 2.10300 / 18.1 | element 5 |
| 10 | -490.072 | d10 | air |  |
| 11 | infinity | 0.31 | air | stop |
| 12 | 9.069 | 4.43 | 1.49710 / 81.6 | element 6, asphere |
| 13 | -32.38 | 1 | air | asphere |
| 14 | 10.055 | 1 | 1.90366 / 31.3 | element 7 |
| 15 | 6.505 | 1.09 | air |  |
| 16 | 7.156 | 1.51 | 1.90043 / 37.4 | element 8 |
| 17 | 11.844 | 0.73 | air |  |
| 18 | 20.71 | 0.5 | 2.00100 / 29.1 | element 9 |
| 19 | 6.095 | 2.72 | 1.49700 / 81.5 | element 10 |
| 20 | -19.85 | d20 | air |  |
| 21 | -9.39 | 2.27 | 1.88202 / 37.2 | element 11, asphere |
| 22 | -7.996 | d22 | air | asphere |
| 23 | infinity | 1 | 1.51633 / 64.1 | prism, filter or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.01039E-04 | -1.29808E-06 | 1.31431E-08 | -1.96751E-10 |
| 13 | 0 | 1.34282E-04 | -1.37313E-06 | 3.87105E-08 | -3.39226E-10 |
| 21 | 0 | -4.18242E-04 | 2.39785E-05 | -1.25243E-06 | 4.46407E-08 |
| 22 | 0 | -5.28389E-05 | 1.91627E-05 | -9.14203E-07 | 2.61457E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.6 | mm | 0.0503 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.37 | mm | 0.0375 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15.61 | mm | 0.0624 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the half angles 59, 13.8 and 7.97 degrees with an image height of 3.2. The next
  example prints the same angles, and there they fit. Here traced rays reach 3.2 mm at 19.2 and 11.5
  degrees in positions 2 and 3. So the angles are doubtful, and the field is given as image height.
