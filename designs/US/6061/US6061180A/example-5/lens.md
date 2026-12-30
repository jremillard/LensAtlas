# Zoom lens, 16 elements, 28.25 to 131.98 mm

- lens: US6061180A/example-5
- source: US6061180A
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.25 to 131.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements and one
aspheric surface. The focal length is 28.25 to 131.98 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.25 | not given | not given | 2.5 | 21 | 3.5 | 2 | 10 | 42.005275 |
| 2 | 59.29 | not given | not given | 20 | 10.57 | 1.88 | 7.96 | 5.66 | 52.435981 |
| 3 | 131.98 | not given | not given | 37.5 | 2.06 | 1.05 | 13.17 | 1.29 | 60.936027 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.667 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 66.799 | 7.9 | 1.6968 / 55.5 | element 2 |
| 3 | -1252.647 | 0.2 | air |  |
| 4 | 57.131 | 4.9 | 1.713 / 53.8 | element 3 |
| 5 | 161.523 | d5 | air |  |
| 6 | 107.659 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 17.598 | 6 | air |  |
| 8 | -81.764 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 51.646 | 0.2 | air |  |
| 10 | 29.19 | 5.2 | 1.84666 / 23.8 | element 6 |
| 11 | -47.175 | 0.5 | air |  |
| 12 | -37.76 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 83.1 | d13 | air |  |
| 14 | 28.965 | 1 | 1.834 / 37.2 | element 8 |
| 15 | 17.428 | 3.4 | 1.60311 / 60.7 | element 9 |
| 16 | -171.007 | d16 | air |  |
| 17 | 34.368 | 3.3 | 1.51742 / 52.4 | element 10 |
| 18 | -33.746 | 1 | 1.76182 / 26.5 | element 11 |
| 19 | -122.933 | d19 | air |  |
| 20 | -34.287 | 1 | 1.713 / 53.8 | element 12 |
| 21 | 76.823 | 2 | 1.84666 / 23.8 | element 13 |
| 22 | 200.236 | d22 | air |  |
| 23 | 92.111 | 6.7 | 1.6968 / 55.5 | element 14 |
| 24 | -26.395 | 0.2 | air | asphere |
| 25 | 74.996 | 2.8 | 1.60311 / 60.7 | element 15 |
| 26 | 1649.375 | 4.8 | air |  |
| 27 | -21.97 | 2 | 1.84666 / 23.8 | element 16 |
| 28 | -47.032 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 0 | 2.64937E-06 | 7.58889E-09 | -3.57526E-11 | 6.6623E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.25 | mm | 0.113 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 59.29 | mm | 0.237 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131.98 | mm | 0.528 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
