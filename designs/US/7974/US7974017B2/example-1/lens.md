# Zoom lens, 7 elements, 5.07 to 24.35 mm, f/2.88 to 6

- lens: US7974017B2/example-1
- source: US7974017B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 24.35
- f_number: 2.88 to 6
- half_field_deg: 42.16 to 8.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 7 aspheric surfaces. The focal length is 5.07 to 24.35 mm at f/2.88 to 6, with a half
field of 42.16 to 8.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 2.88 | 42.155 | 17.41 | 1 | 2.1 | 2 |
| 2 | 11.51 | 4.38 | 17.78 | 6.09 | 5.19 | 4.03 | 1.97 |
| 3 | 24.35 | 6 | 8.525 | 1.5 | 13.91 | 5.89 | 1.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.083 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.768 | 1.4 | air | asphere |
| 3 | 10.334 | 1.9 | 2.0017 / 20.64 | element 2 |
| 4 | 26.408 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.002 | 2.15 | 1.497 / 81.54 | element 3, asphere |
| 7 | -11.385 | 0.05 | air | asphere |
| 8 | 5.479 | 1.7 | 1.883 / 40.76 | element 4 |
| 9 | 68.227 | 0.5 | 2.0033 / 28.27 | element 5 |
| 10 | 3.568 | 1.65 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | -49.269 | 0.7 | 1.497 / 81.54 | element 6 |
| 13 | 25.077 | d13 | air | asphere |
| 14 | 19.132 | 1.9 | 1.85135 / 40.1 | element 7, asphere |
| 15 | -17.405 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.20847E-04 | -5.71991E-06 | 5.00877E-08 | 0 |
| 2 | 0 | -4.56869E-05 | -1.68478E-06 | -3.14664E-07 | 1.49291E-09 |
| 6 | 0 | -6.82322E-04 | -1.81824E-05 | -1.16955E-06 | 0 |
| 7 | 0 | 3.1692E-04 | -1.93076E-05 | -4.66867E-07 | 0 |
| 13 | 0 | 1.98305E-04 | -1.3164E-05 | 0 | 0 |
| 14 | 0 | 5E-04 | 0 | 0 | 0 |
| 15 | 0 | 9.87383E-04 | -8.17534E-06 | 1.62332E-07 | -3.43516E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.51 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.155 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.51 | mm | 0.046 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.47 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.35 | mm | 0.0974 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.68 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
