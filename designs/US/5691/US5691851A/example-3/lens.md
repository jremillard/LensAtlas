# Zoom lens, 13 elements, 35 to 110 mm, f/3.7 to 8.2

- lens: US5691851A/example-3
- source: US5691851A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 110
- f_number: 3.7 to 8.2
- half_field_deg: 31.7 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 2 aspheric
surfaces. The focal length is 35 to 110 mm at f/3.7 to 8.2, with a half field of 31.7 to 11.15
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35 | 3.7 | 31.7 | 5.67 | 0.94 | 1.75 | 16.96 | 5.447928 |
| 2 | 61.62 | not given | not given | 3.16 | 3.45 | 18.58 | 8.39 | 19.421336 |
| 3 | 110 | 8.2 | 11.15 | 0.9 | 5.71 | 21.9 | 2.47 | 51.564012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.16 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 139.61 | 0.41 | air |  |
| 3 | 163.84 | 3 | 1.80518 / 25.4 | element 2 |
| 4 | -107.84 | 1.1 | 1.66998 / 39.3 | element 3 |
| 5 | 76.56 | d5 | air |  |
| 6 | 36.05 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 25.55 | 3.8 | 1.48749 / 70.2 | element 5 |
| 8 | -389.95 | d8 | air |  |
| 9 | 45.54 | 3.2 | 1.56873 / 63.2 | element 6 |
| 10 | -160.77 | d10 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | -20.88 | 0.87 | 1.64769 / 33.8 | element 7 |
| 13 | -233.98 | 2 | air |  |
| 14 | -159.29 | 0.78 | 1.48749 / 70.2 | element 8 |
| 15 | 46.64 | 2.1 | 1.84666 / 23.8 | element 9 |
| 16 | -49.54 | 5.6 | air |  |
| 17 | 35.02 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 14.7 | 5.5 | 1.58313 / 59.4 | element 11 |
| 19 | -28.48 | d19 | air | asphere |
| 20 | -19.9 | 3.5 | 1.84666 / 23.8 | element 12 |
| 21 | -17.24 | 4.5 | air |  |
| 22 | -16.95 | 1.5 | 1.7725 / 49.6 | element 13, asphere |
| 23 | 483.96 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.888 | 1.21E-05 | 1.06E-07 | -1.47E-09 |
| 22 | 0 | 8.13E-06 | 2.25E-08 | -1.09E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 61.62 | mm | 0.246 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 110 | mm | 0.44 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
