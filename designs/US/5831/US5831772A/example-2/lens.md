# Zoom lens, 9 elements, 39.18 to 111.77 mm, f/3.9 to 8.4

- lens: US5831772A/example-2
- source: US5831772A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 111.77
- f_number: 3.9 to 8.4
- half_field_deg: 28.9 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.18 to 111.77 mm at f/3.9 to 8.4, with a half field of 28.9
to 10.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.18 | 3.9 | 28.9 | 3.65 | 16.2 | 5.952552 |
| 2 | 66.96 | not given | not given | 13.61 | 7.26 | 25.947134 |
| 3 | 111.77 | 8.4 | 10.95 | 21.5 | 1.09 | 55.817657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.66 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 26.82 | 0.7 | air |  |
| 3 | 21.75 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | 122.57 | d4 | air |  |
| 5 | infinity | 1.6 | air | stop |
| 6 | -15.65 | 1.2 | 1.48749 / 70.2 | element 3 |
| 7 | -123.22 | 7.38 | 1.80518 / 25.4 | element 4 |
| 8 | -31.96 | 2.92 | air |  |
| 9 | 34.05 | 1.1 | 1.84666 / 23.8 | element 5 |
| 10 | 15.62 | 4.2 | 1.58313 / 59.4 | element 6 |
| 11 | -27.85 | d11 | air | asphere |
| 12 | -31.89 | 2.6 | 1.84666 / 23.8 | element 7 |
| 13 | -21.55 | 0.15 | air |  |
| 14 | -34.99 | 1.4 | 1.713 / 53.8 | element 8 |
| 15 | -365.81 | 4.32 | air |  |
| 16 | -21.61 | 1.7 | 1.7432 / 49.3 | element 9 |
| 17 | -129.8 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.538 | 5.91E-06 | -4.58E-08 | 1.07E-09 | -1.73E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 66.96 | mm | 0.268 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 111.77 | mm | 0.447 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
