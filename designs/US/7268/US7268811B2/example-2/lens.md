# Zoom lens, 9 elements, 28.9 to 101.35 mm, f/3.97 to 5.88

- lens: US7268811B2/example-2
- source: US7268811B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.35
- f_number: 3.97 to 5.88
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 28.9 to 101.35 mm at f/3.97 to 5.88, with a half field of 36.8
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.97 | 36.8 | 3.14 | 18.66 | 8.13 | 39.033242 |
| 2 | 50.37 | not given | not given | 11.78 | 9.28 | 4.09 | 52.611243 |
| 3 | 101.35 | 5.88 | 12.05 | 33.89 | 2.61 | 0.81 | 63.088683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.916 | 8.19 | 1.638539 / 55.4 | element 1 |
| 2 | -125.371 | 2.1 | 1.84666 / 23.9 | element 2 |
| 3 | 1866.328 | d3 | air |  |
| 4 | 159.427 | 1.4 | 1.743198 / 49.3 | element 3 |
| 5 | 14.314 | 5.32 | air |  |
| 6 | -62.299 | 1.1 | 1.712995 / 53.9 | element 4 |
| 7 | 29.793 | 0.12 | air |  |
| 8 | 23.037 | 3.45 | 1.84666 / 23.9 | element 5 |
| 9 | 343.895 | d9 | air |  |
| 10 | infinity | 0.4 | air | stop |
| 11 | 38.23 | 2.5 | 1.6779 / 55.3 | element 6 |
| 12 | -47.53 | 0.37 | air |  |
| 13 | -31.142 | 1 | 1.805181 / 25.4 | element 7 |
| 14 | -490.413 | d14 | air |  |
| 15 | 17.86 | 4.31 | 1.48749 / 70.2 | element 8 |
| 16 | -59.415 | 9.49 | air |  |
| 17 | -22.638 | 1.8 | 1.58306 / 30.2 | element 9 |
| 18 | -37.897 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | 5.92079E-05 | 3.34495E-07 | -1.04846E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50.37 | mm | 0.201 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
