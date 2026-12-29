# Zoom lens, 14 elements, 30 to 100.01 mm, f/3.8 to 8.2

- lens: US5691851A/example-13
- source: US5691851A
- example: Example 13, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 100.01
- f_number: 3.8 to 8.2
- half_field_deg: 35.8 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 30 to 100.01 mm at f/3.8 to 8.2, with a half field of 35.8 to
12.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30 | 3.8 | 35.8 | 1.1 | 10.06 | 2.92 | 12.9 | 4.977735 |
| 2 | 56.16 | not given | not given | 3.17 | 7.99 | 15.02 | 4.99 | 22.480967 |
| 3 | 100.01 | 8.2 | 12.2 | 8.13 | 3.02 | 25.61 | 1.58 | 43.129482 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.51 | 2.5 | 1.48749 / 70.2 | element 1 |
| 2 | -60.06 | d2 | air |  |
| 3 | -86.13 | 2 | 1.76182 / 26.5 | element 2 |
| 4 | -46.48 | 1.3 | 1.63854 / 55.4 | element 3 |
| 5 | 37.68 | d5 | air |  |
| 6 | 28.74 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 20.87 | 3.8 | 1.48749 / 70.2 | element 5 |
| 8 | -2684.27 | 0.3 | air |  |
| 9 | 36.29 | 2.8 | 1.60311 / 60.7 | element 6 |
| 10 | -217.74 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | -18.69 | 0.87 | 1.64769 / 33.8 | element 7 |
| 13 | -126.83 | 2 | air |  |
| 14 | -485.52 | 0.7 | 1.48749 / 70.2 | element 8 |
| 15 | 45.24 | 1.8 | 1.84666 / 23.8 | element 9 |
| 16 | -40.48 | 4.97 | air |  |
| 17 | 40.96 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 13.82 | 5.9 | 1.58313 / 59.4 | element 11 |
| 19 | -23.92 | d19 | air | asphere |
| 20 | -31.77 | 3.2 | 1.84666 / 23.8 | element 12 |
| 21 | -19.52 | 0.2 | air |  |
| 22 | -23.46 | 1.3 | 1.7432 / 49.3 | element 13 |
| 23 | -245.47 | 3.9 | air |  |
| 24 | -23.35 | 1.5 | 1.72 / 50.3 | element 14 |
| 25 | -226.34 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 2.79 | 4.36E-05 | 3.06E-08 | 7.74E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 56.16 | mm | 0.225 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 100.01 | mm | 0.4 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
