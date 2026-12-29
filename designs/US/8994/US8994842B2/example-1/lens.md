# Zoom lens, 8 elements, 14.27 to 41.17 mm, f/3.7 to 5.8

- lens: US8994842B2/example-1
- source: US8994842B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.27 to 41.17
- f_number: 3.7 to 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 6 aspheric surfaces. The focal length is 14.27 to 41.17 mm at
f/3.7 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 11.15.
- Image plane at the printed distance, the last thickness.

| position | focal length | image height | F-number | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.27 | 10.07 | 3.7 | 27.79 | 1.95 | 8.59 |
| 2 | 24.9 | 11.15 | 4.6 | 11.65 | 6.02 | 15.21 |
| 3 | 41.17 | 11.15 | 5.8 | 3.2 | 10.88 | 25.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.66 | 1.8 | 1.788 / 47.37 | element 1 |
| 2 | 12.332 | 4.02 | air |  |
| 3 | 80 | 2.01 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 19.284 | 2.79 | air | asphere |
| 5 | 21.15 | 2.88 | 1.84666 / 23.78 | element 3 |
| 6 | 47.921 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 14.567 | 3.04 | 1.58209 / 59.46 | element 4, asphere |
| 9 | -35.255 | 4.34 | air | asphere |
| 10 | -98.206 | 1.78 | 1.801 / 34.97 | element 5 |
| 11 | 10.111 | 4.23 | 1.48749 / 70.23 | element 6 |
| 12 | -15.756 | d12 | air |  |
| 13 | 104.244 | 1.78 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 22.112 | d14 | air | asphere |
| 15 | -46.801 | 1.76 | 1.80518 / 25.42 | element 8 |
| 16 | -29.294 | 14.01 | air |  |
| 17 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 55.206 | 3.61587E-05 | -4.90569E-07 | 5.56253E-09 | -2.97659E-11 |
| 4 | -0.639 | 2.53915E-05 | -3.8722E-07 | 2.80346E-09 | -1.81533E-11 |
| 8 | 0 | -2.82063E-05 | -2.06359E-07 | 7.86736E-09 | -1.77341E-10 |
| 9 | 0 | 4.86449E-05 | -2.4322E-07 | 7.79158E-09 | -1.74694E-10 |
| 13 | 10.752 | -4.8953E-05 | 1.95403E-06 | -3.3907E-08 | 5.00099E-10 |
| 14 | 3.686 | -7.81833E-05 | 1.74053E-06 | -3.92602E-08 | 5.00369E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.27 | mm | 0.0571 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.9 | mm | 0.0996 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.17 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 10.07 mm at position 1: no field angle is given for it.
- Image height 11.15 mm at position 2: no field angle is given for it.
- Image height 11.15 mm at position 3: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the text prints these heights.
