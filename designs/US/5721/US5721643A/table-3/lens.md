# Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2

- lens: US5721643A/table-3
- source: US5721643A
- example: Table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.8 to 117
- f_number: 3.6 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 30.8 to 117 mm at f/3.6 to 10.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 30.8 | 3.6 | not given | 2.09 | 15.094 | 5.572179 |
| 2 | 80 | 7.5 | not given | 23.828 | 5.701 | 35.569128 |
| 3 | 117 | 10.2 | not given | 29.844 | 3.33 | 56.888414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.929 | 3.3 | 1.834 / 37.34 | element 1 |
| 2 | -38.018 | 0.1 | air |  |
| 3 | 99.191 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -30.584 | d4 | air |  |
| 5 | 13.907 | 1.75 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 12.046 | 1.95 | air | asphere |
| 7 | -68.673 | 6.65 | 1.48749 / 70.44 | element 4 |
| 8 | -10.86 | d8 | air |  |
| 9 | -36.743 | 3.8 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -15.74 | 1.65 | air | asphere |
| 11 | -10.902 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | -15603.054 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -1.2384E-04 | 0 | -4.9649E-06 | 0 | 5.9053E-10 | 0 | 2.4701E-10 | 0 | -2.2903E-11 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -4.7795E-05 | 0 | -7.6169E-06 | 0 | 9.4915E-08 | 0 | -1.5989E-09 | 0 | -1.8444E-11 | 0 | 0 | 0 | 0 |
| 9 | 0 | -5.6215E-04 | 4.2957E-04 | -1.0922E-04 | 1.3641E-05 | 3.123E-07 | -2.1337E-07 | -2.3069E-09 | 2.6746E-09 | 7.3951E-11 | -2.6053E-11 | 1.0649E-14 | 1.2293E-14 | 2.4174E-15 | 3.4775E-16 |
| 10 | 0 | -5.7959E-04 | 2.4716E-04 | -3.8955E-05 | -1.5897E-06 | 1.2966E-07 | 2.3561E-07 | -3.7356E-08 | 6.6586E-11 | 2.6185E-10 | -1.1542E-11 | 1.0745E-14 | 1.4575E-15 | -1.3274E-16 | -4.1584E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8 | mm | 0.123 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.4 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.58 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the odd terms and those above A13 without their columns. They belong
  to surfaces 9 and 10: only then do rays at the edge of the opening meet the axis at the focus.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
