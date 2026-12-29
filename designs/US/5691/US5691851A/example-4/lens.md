# Zoom lens, 14 elements, 35 to 110.12 mm, f/3.7 to 8.2

- lens: US5691851A/example-4
- source: US5691851A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 110.12
- f_number: 3.7 to 8.2
- half_field_deg: 31.7 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 35 to 110.12 mm at f/3.7 to 8.2, with a half field of 31.7 to
11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35 | 3.7 | 31.7 | 6.86 | 0.93 | 2.26 | 15.29 | 5.275056 |
| 2 | 62.65 | not given | not given | 3.28 | 4.5 | 19.08 | 6.95 | 18.344936 |
| 3 | 110.12 | 8.2 | 11.1 | 0.94 | 6.85 | 23.81 | 1.24 | 46.554408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -209.03 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 127.91 | 0.41 | air |  |
| 3 | 143.81 | 3 | 1.80518 / 25.4 | element 2 |
| 4 | -90.07 | 1.1 | 1.66998 / 39.3 | element 3 |
| 5 | 50.47 | d5 | air |  |
| 6 | 36.53 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 25.31 | 3.8 | 1.48749 / 70.2 | element 5 |
| 8 | -1105.62 | d8 | air |  |
| 9 | 36.04 | 3.2 | 1.56873 / 63.2 | element 6 |
| 10 | -160.41 | d10 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | -21.36 | 0.87 | 1.64769 / 33.8 | element 7 |
| 13 | -289.38 | 2 | air |  |
| 14 | -78.97 | 0.78 | 1.48749 / 70.2 | element 8 |
| 15 | 46.97 | 2.1 | 1.84666 / 23.8 | element 9 |
| 16 | -48.67 | 5.6 | air |  |
| 17 | 32.95 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 14.36 | 5.5 | 1.58313 / 59.4 | element 11 |
| 19 | -27.03 | d19 | air | asphere |
| 20 | -30.81 | 3.5 | 1.84666 / 23.8 | element 12 |
| 21 | -19.27 | 0.2 | air |  |
| 22 | -30.53 | 1.3 | 1.8061 / 41 | element 13 |
| 23 | -115.65 | 4.89 | air |  |
| 24 | -18.03 | 1.5 | 1.7859 / 44.2 | element 14 |
| 25 | -118.71 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.377 | 1.57E-05 | 3.17E-08 | -8.36E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 62.65 | mm | 0.251 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 110.12 | mm | 0.44 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
