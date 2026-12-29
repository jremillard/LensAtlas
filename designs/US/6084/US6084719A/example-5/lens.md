# Zoom projection lens, 10 elements, 24.33 to 25.77 mm

- lens: US6084719A/example-5
- source: US6084719A
- example: Example 5, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.33 to 25.77
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 10
elements and one aspheric surface. The focal length is 24.33 to 25.77 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 |
|---|---|---|---|---|---|---|
| 1 | 24.33 | not given | not given | 4.57 | 1 | 25.880257 |
| 2 | 25.77 | not given | not given | 1.1 | 4.87 | 25.729197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.5 | 3 | 1.49377 / 57.1 | element 1 |
| 2 | 28 | 10.31 | air | asphere |
| 3 | 37.538 | 3 | 1.51793 / 64.2 | element 2 |
| 4 | 27.264 | 10.07 | air |  |
| 5 | 36.106 | 3 | 1.51793 / 64.2 | element 3 |
| 6 | 24.954 | 38.04 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 61.748 | 5.33 | 1.8125 / 25.4 | element 4 |
| 9 | -5581.296 | 16.25 | air |  |
| 10 | -52 | 2.6 | 1.80554 / 25.6 | element 5 |
| 11 | 71.667 | 13.9 | 1.62556 / 58.2 | element 6 |
| 12 | -44.312 | 0.1 | air |  |
| 13 | -1967.957 | 7.23 | 1.63722 / 54.4 | element 7 |
| 14 | -75.054 | d14 | air |  |
| 15 | 85.543 | 8.96 | 1.7688 / 43.7 | element 8 |
| 16 | -161.197 | 4.87 | air |  |
| 17 | -57.59 | 2 | 1.8125 / 25.4 | element 9 |
| 18 | 380.827 | 0.2 | air |  |
| 19 | 59.5 | 11.04 | 1.69799 / 55.5 | element 10 |
| 20 | -642.446 | 3 | air |  |
| 21 | infinity | 4.9 | 1.492 / 58.6 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.989225 | 3.13527E-06 | -8.99513E-10 | 1.2318E-12 | -7.66208E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.33 | mm | 0.0973 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 25.77 | mm | 0.103 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
