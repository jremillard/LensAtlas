# Zoom lens, 9 elements, 4.53 to 30.44 mm, f/2.9 to 6

- lens: US8049969B2/example-1
- source: US8049969B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 30.44
- f_number: 2.9 to 6
- half_field_deg: 44.77 to 7.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.53 to 30.44 mm at
f/2.9 to 6, with a half field of 44.77 to 7.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 2.9 | 44.765 | 26.79 | 1.45 | 2.1 | 1.73 |
| 2 | 14.89 | 4.92 | 14.495 | 5.67 | 5.28 | 7.57 | 4.48 |
| 3 | 30.44 | 6 | 7.14 | 1.75 | 12.48 | 14.34 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.803 | 0.69 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 7.298 | 3.1 | air | asphere |
| 3 | 8.646 | 2 | 2.00179 / 19.31 | element 2, asphere |
| 4 | 10.745 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 9.134 | 1.8 | 1.51633 / 64.14 | element 3, asphere |
| 7 | -100 | 0.05 | air | asphere |
| 8 | 29.474 | 2.17 | 1.497 / 81.54 | element 4 |
| 9 | -15.791 | 0.05 | air |  |
| 10 | 8.353 | 2.29 | 1.85135 / 40.1 | element 5 |
| 11 | -83.213 | 0.5 | 2.0033 / 28.27 | element 6 |
| 12 | 5.29 | 1.1 | air |  |
| 13 | -253.21 | 1.3 | 1.497 / 81.54 | element 7 |
| 14 | -17.719 | d14 | air |  |
| 15 | -11.458 | 0.74 | 1.497 / 81.54 | element 8 |
| 16 | 111.808 | d16 | air |  |
| 17 | 18.823 | 2.8 | 1.63854 / 55.38 | element 9, asphere |
| 18 | -16.695 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.87289E-04 | -5.00851E-06 | 2E-08 | 0 |
| 2 | 0 | -5.4518E-06 | 1.16965E-05 | -8.44512E-08 | -1.88012E-09 |
| 3 | 0 | -5.9247E-04 | 4.38677E-06 | 1.33432E-10 | 0 |
| 4 | 0 | -5.24331E-04 | 5.02508E-06 | 0 | 0 |
| 6 | 0 | -4.1735E-04 | -5.33984E-07 | -4.56526E-07 | 0 |
| 7 | 0 | -2.48178E-05 | -1.79353E-06 | -3.9055E-07 | 0 |
| 17 | 0 | -9.71161E-05 | -1.76591E-06 | -4.40666E-08 | -4E-09 |
| 18 | 0 | 2.02297E-05 | -1.06127E-06 | -1.47493E-07 | -8.3294E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.24 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.765 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.89 | mm | 0.0596 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.99 | mm | 0.024 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 30.44 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
