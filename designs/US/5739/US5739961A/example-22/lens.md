# Zoom lens, 11 elements, 1 to 12.34 mm, f/1.85 to 2.6

- lens: US5739961A/example-22
- source: US5739961A
- example: Example 22, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.34
- f_number: 1.85 to 2.6
- half_field_deg: 34.75 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and one
aspheric surface. The focal length is 1 to 12.34 mm at f/1.85 to 2.6, with a half field of 34.75 to
3.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.75 | 0.17 | 4.44 | 2 | 1.02316 |
| 2 | 3.7 | not given | not given | 2.92 | 1.39 | 1.22 | 2.118806 |
| 3 | 12.34 | 2.6 | 3.2 | 4.75 | 0.26 | 1.68 | 0.952733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.447 | 0.261 | 1.84666 / 23.8 | element 1 |
| 2 | 6.088 | 0.277 | air |  |
| 3 | 9.229 | 0.827 | 1.6968 / 55.5 | element 2 |
| 4 | -65.521 | 0.044 | air |  |
| 5 | 4.816 | 0.958 | 1.6968 / 55.5 | element 3 |
| 6 | 51.811 | d6 | air |  |
| 7 | 14.835 | 0.174 | 1.7725 / 49.6 | element 4 |
| 8 | 1.405 | 0.631 | air |  |
| 9 | -4.151 | 0.152 | 1.72 / 50.3 | element 5 |
| 10 | 1.991 | 0.174 | air |  |
| 11 | 2.304 | 0.479 | 1.84666 / 23.8 | element 6 |
| 12 | 14.433 | d12 | air |  |
| 13 | infinity | 0.326 | air | stop |
| 14 | 6.782 | 0.653 | 1.58313 / 59.4 | element 7 |
| 15 | -3.033 | 0.112 | air |  |
| 16 | -2.25 | 0.217 | 1.60342 / 38 | element 8 |
| 17 | -3.454 | d17 | air |  |
| 18 | 3.161 | 0.174 | 1.84666 / 23.8 | element 9 |
| 19 | 1.761 | 0.74 | 1.51633 / 64.2 | element 10 |
| 20 | -6.36 | 0.043 | air |  |
| 21 | 50.816 | 0.413 | 1.48749 / 70.2 | element 11 |
| 22 | -6.79 | 1.089 | air | asphere |
| 23 | infinity | 1.089 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -0.0000000001857 | 4.377E-07 | -1.216E-08 | -1.762E-07 | -1.076E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 22 in text.md |
| f_2 | focal length | position 2 | 3.7 | mm | 0.051 | printed | lens table of Example 22 in text.md |
| f_3 | focal length | position 3 | 12.34 | mm | 0.0494 | printed | lens table of Example 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
