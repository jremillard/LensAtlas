# Zoom lens, 14 elements, 30.43 to 100 mm, f/3.7 to 8.2

- lens: US5691851A/example-6
- source: US5691851A
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.43 to 100
- f_number: 3.7 to 8.2
- half_field_deg: 35.4 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 30.43 to 100 mm at f/3.7 to 8.2, with a half field of 35.4 to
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

| position | focal length | F-number | half field (deg) | d3 | d5 | d10 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 30.43 | 3.7 | 35.4 | 1.5 | 7.34 | 2.58 | 1.7 | 12.55 | 5.5055 |
| 2 | 55.51 | not given | not given | 1.5 | 7.34 | 9.48 | 5.52 | 4.96 | 24.008081 |
| 3 | 100 | 8.2 | 12.2 | 4.73 | 4.11 | 21.6 | 7.12 | 0.8 | 46.945709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -677.46 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | -69.17 | 1.2 | 1.6968 / 55.5 | element 2 |
| 3 | 63.43 | d3 | air |  |
| 4 | 3704.92 | 1.3 | 1.65844 / 50.9 | element 3 |
| 5 | 45.6 | d5 | air |  |
| 6 | 32.6 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 22.08 | 3.2 | 1.48749 / 70.2 | element 5 |
| 8 | -224.31 | 0.3 | air |  |
| 9 | 36.51 | 2.7 | 1.60311 / 60.7 | element 6 |
| 10 | -122.67 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -17.93 | 0.87 | 1.64769 / 33.8 | element 7 |
| 13 | -71.56 | 2 | air |  |
| 14 | -228 | 0.7 | 1.48749 / 70.2 | element 8 |
| 15 | 44.17 | 1.8 | 1.84666 / 23.8 | element 9 |
| 16 | -46.21 | 5.17 | air |  |
| 17 | 39.16 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 13.54 | 5.6 | 1.58313 / 59.4 | element 11 |
| 19 | -22.09 | d19 | air | asphere |
| 20 | -36.36 | 3.6 | 1.84666 / 23.8 | element 12 |
| 21 | -18.73 | 0.2 | air |  |
| 22 | -22.97 | 1.3 | 1.7859 / 44.2 | element 13 |
| 23 | -161.56 | 4.5 | air |  |
| 24 | -18.57 | 1.5 | 1.72916 / 54.7 | element 14 |
| 25 | -232.78 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.397 | 1.18E-05 | 7.44E-08 | -1.47E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.43 | mm | 0.122 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 55.51 | mm | 0.222 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
