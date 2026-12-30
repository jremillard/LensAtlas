# Zoom lens, 17 elements, 28.82 to 131.94 mm

- lens: US6061180A/example-8
- source: US6061180A
- example: Example 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 131.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and one
aspheric surface. The focal length is 28.82 to 131.94 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.82 | not given | not given | 2.5 | 18.5 | 1 | 1 | 9.5 | 41.167564 |
| 2 | 56.77 | not given | not given | 19.5 | 10.7 | 2.96 | 3.35 | 5.18 | 48.975668 |
| 3 | 131.94 | not given | not given | 36.5 | 1.9 | 3.38 | 6.87 | 1.25 | 57.773491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.235 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 60.975 | 8.6 | 1.6968 / 55.5 | element 2 |
| 3 | 877.867 | 0.2 | air |  |
| 4 | 50.49 | 6.8 | 1.713 / 53.8 | element 3 |
| 5 | 135.038 | d5 | air |  |
| 6 | 81.95 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 15.777 | 6.5 | air |  |
| 8 | -70.847 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 38.187 | 0.2 | air |  |
| 10 | 26.169 | 5.3 | 1.84666 / 23.8 | element 6 |
| 11 | -37.598 | 0.5 | air |  |
| 12 | -31.906 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 121.151 | d13 | air |  |
| 14 | 25.727 | 1 | 1.834 / 37.2 | element 8 |
| 15 | 15.091 | 4 | 1.65844 / 50.9 | element 9 |
| 16 | -54.842 | d16 | air |  |
| 17 | 35.066 | 3.4 | 1.51742 / 52.4 | element 10 |
| 18 | -22.39 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -218.578 | d19 | air |  |
| 20 | -133.804 | 2.2 | 1.84666 / 23.8 | element 12 |
| 21 | -25.6 | 1 | 1.70154 / 41.2 | element 13 |
| 22 | 36.651 | 1.7 | air |  |
| 23 | -36.411 | 1 | 1.834 / 37.2 | element 14 |
| 24 | -79.18 | d24 | air |  |
| 25 | 70.535 | 7.2 | 1.6968 / 55.5 | element 15 |
| 26 | -27.39 | 0.2 | air | asphere |
| 27 | 103.445 | 2.7 | 1.60311 / 60.7 | element 16 |
| 28 | -491.553 | 5.1 | air |  |
| 29 | -23.133 | 2 | 1.84666 / 23.8 | element 17 |
| 30 | -40.203 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | 0 | 3.59281E-06 | 7.08994E-09 | -2.19861E-11 | 2.18379E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 56.77 | mm | 0.227 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 131.94 | mm | 0.528 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
