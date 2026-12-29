# Zoom lens, 14 elements, 35 to 106 mm, f/3.9 to 7.6

- lens: US5691851A/example-9
- source: US5691851A
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 106
- f_number: 3.9 to 7.6
- half_field_deg: 31.7 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 35 to 106 mm at f/3.9 to 7.6, with a half field of 31.7 to
11.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35 | 3.9 | 31.7 | 1.1 | 5.82 | 3.51 | 16.84 | 5.01045 |
| 2 | 60.25 | not given | not given | 2.38 | 4.53 | 14.32 | 8.5 | 22.274538 |
| 3 | 106 | 7.6 | 11.55 | 4.06 | 2.85 | 28.26 | 1.99 | 45.277865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.23 | 2.5 | 1.48749 / 70.2 | element 1 |
| 2 | -53.54 | d2 | air |  |
| 3 | -62.78 | 2 | 1.76182 / 26.5 | element 2 |
| 4 | -39.42 | 1.3 | 1.63854 / 55 | element 3 |
| 5 | 36.74 | d5 | air |  |
| 6 | 30.48 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 22.22 | 3.8 | 1.48749 / 70.2 | element 5 |
| 8 | -240.21 | 0.3 | air |  |
| 9 | 36.74 | 2.8 | 1.60311 / 60.7 | element 6 |
| 10 | -166.62 | d10 | air |  |
| 11 | -18.91 | 0.87 | 1.64769 / 33.8 | element 7 |
| 12 | -123.06 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -156.26 | 0.7 | 1.48749 / 70.2 | element 8 |
| 15 | 42.83 | 1.8 | 1.84666 / 23.8 | element 9 |
| 16 | -36.5 | 4.97 | air |  |
| 17 | 46.04 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 13.31 | 5.9 | 1.58313 / 59.4 | element 11 |
| 19 | -27.43 | d19 | air | asphere |
| 20 | -33.93 | 3.2 | 1.84666 / 23.8 | element 12 |
| 21 | -19.8 | 0.2 | air |  |
| 22 | -23.32 | 1.3 | 1.7432 / 49.3 | element 13 |
| 23 | -249.42 | 3.9 | air |  |
| 24 | -24.35 | 1.5 | 1.72 / 50.3 | element 14 |
| 25 | -128.73 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.569 | 1.26E-05 | 1.04E-09 | -1.93E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 60.25 | mm | 0.241 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 106 | mm | 0.424 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
