# Zoom lens, 10 elements, 5.1 to 29.5 mm, f/2.9 to 4.1

- lens: US6101043A/example-4
- source: US6101043A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.5
- f_number: 2.9 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 10 elements and 6
aspheric surfaces. The focal length is 5.1 to 29.5 mm at f/2.9 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.9 | not given | 0.5 | 9.983 | 5.144 | 1 | 4.044692 |
| 2 | 12 | 3.38 | not given | 5.897 | 4.586 | 2.684 | 3.459 | 4.034031 |
| 3 | 29.5 | 4.1 | not given | 9.983 | 0.5 | 0.2 | 5.944 | 4.051848 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.378 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 21.278 | 3.321 | 1.60311 / 60.74 | element 2 |
| 3 | -69.047 | 0.1 | air |  |
| 4 | 13.046 | 1.674 | 1.713 / 53.93 | element 3 |
| 5 | 22.328 | d5 | air |  |
| 6 | 22.712 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 5.535 | 2.79 | air |  |
| 8 | -7.538 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 7.065 | 1.428 | 1.84666 / 23.82 | element 6 |
| 10 | -50.971 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 11.185 | 1.63 | 1.6968 / 56.47 | element 7, asphere |
| 13 | -17.692 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 325.535 | d14 | air | asphere |
| 15 | 5.637 | 3.627 | 1.6228 / 56.88 | element 9 |
| 16 | -21.578 | 0.509 | air |  |
| 17 | 116 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 9.196 | d18 | air | asphere |
| 19 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.0767E-04 | -3.4613E-05 | 1.4147E-06 | 0 |
| 10 | 0 | 1.8081E-04 | -9.4386E-06 | -4.6661E-07 | 7.9702E-08 |
| 12 | 0 | 2.7751E-05 | -2.9005E-05 | 5.8934E-06 | -4.2363E-07 |
| 14 | 0 | 1.106E-04 | -3.7336E-06 | 5.3196E-08 | 3.6713E-08 |
| 17 | 0 | -6.5248E-04 | -1.722E-05 | -1.8944E-06 | 0 |
| 18 | 0 | 1.4749E-03 | 6.0592E-05 | 9.4892E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
