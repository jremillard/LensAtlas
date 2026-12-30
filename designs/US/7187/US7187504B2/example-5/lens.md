# Zoom lens, 13 elements, 1 to 19.51 mm, f/1.65 to 3.69

- lens: US7187504B2/example-5
- source: US7187504B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.51
- f_number: 1.65 to 3.69
- half_field_deg: 28.75 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick up apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 1 to 19.51 mm
at f/1.65 to 3.69, with a half field of 28.75 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.75 | 0.15 | 6.68 | 0.86 | 1.17 | 0.546859 |
| 2 | 9.39 | not given | not given | 5.55 | 1.07 | 2.03 | 0.21 | 0.520091 |
| 3 | 19.51 | 3.69 | 1.6 | 6.57 | 0.19 | 0.29 | 1.8 | 0.539447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.396 | 0.29 | 1.84666 / 23.9 | element 1 |
| 2 | 6.685 | 0.12 | air |  |
| 3 | 8.354 | 0.8 | 1.43387 / 95.1 | element 2 |
| 4 | -44.119 | 0.05 | air |  |
| 5 | 5.481 | 0.83 | 1.603112 / 60.6 | element 3 |
| 6 | 33.961 | d6 | air |  |
| 7 | 15.602 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.494 | 0.53 | air |  |
| 9 | -2.164 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 7.953 | 0.21 | air |  |
| 11 | 6.163 | 0.49 | 1.84666 / 23.9 | element 6 |
| 12 | -4.992 | d12 | air |  |
| 13 | 6.038 | 0.72 | 1.696797 / 55.5 | element 7, asphere |
| 14 | -5.632 | 0.24 | air | asphere |
| 15 | infinity | 0.49 | air | stop |
| 16 | 27.735 | 0.17 | 1.846659 / 23.8 | element 8 |
| 17 | 2.6 | 0.8 | 1.696797 / 55.5 | element 9 |
| 18 | -3.992 | d18 | air |  |
| 19 | -3.928 | 0.15 | 1.603112 / 60.6 | element 10 |
| 20 | 1.292 | 0.49 | 1.84666 / 23.9 | element 11 |
| 21 | 2.111 | d21 | air |  |
| 22 | 2.383 | 0.15 | 1.84666 / 23.9 | element 12 |
| 23 | 1.152 | 1.19 | 1.583126 / 59.4 | element 13 |
| 24 | -1.961 | 0.24 | air | asphere |
| 25 | infinity | 0.9 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 1.78667 | -5.39312E-03 | -1.27489E-03 | 8.32487E-04 | 9.08016E-06 | -8.06772E-05 |
| 14 | 0.604054 | 3.39022E-03 | -1.27568E-04 | 3.19784E-04 | 4.9884E-05 | -6.39042E-05 |
| 24 | -7.00958 | -8.51094E-02 | 4.84721E-02 | 4.98282E-02 | -1.32411E-01 | 6.47299E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.39 | mm | 0.0376 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 19.51 | mm | 0.078 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
