# Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2

- lens: US5721643A/table-2
- source: US5721643A
- example: Table 2, in text.md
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
| 1 | 30.8 | 3.6 | not given | 2.087 | 15.03 | 5.603346 |
| 2 | 80 | 7.5 | not given | 24.133 | 5.69 | 35.501585 |
| 3 | 117 | 10.2 | not given | 30.127 | 3.33 | 56.817194 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.717 | 3.3 | 1.834 / 37.34 | element 1 |
| 2 | -37.495 | 0.1 | air |  |
| 3 | 104.662 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -30.222 | d4 | air |  |
| 5 | 13.815 | 1.75 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 11.971 | 1.95 | air | asphere |
| 7 | -71.35 | 6.65 | 1.48749 / 70.44 | element 4 |
| 8 | -10.889 | d8 | air |  |
| 9 | -35.987 | 3.823 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -15.62 | 1.64 | air | asphere |
| 11 | -10.902 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | -71123.744 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -1.2982E-04 | 0 | -4.9704E-06 | 0 | 3.8381E-10 | 0 | 2.4522E-10 | 0 | -2.2912E-11 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -5.8531E-05 | 0 | -7.5738E-06 | 0 | 9.5197E-08 | 0 | -1.598E-09 | 0 | -1.8443E-11 | 0 | 0 | 0 | 0 |
| 9 | 0 | -5.9265E-04 | 4.3632E-04 | -1.0846E-04 | 1.3666E-05 | 3.1081E-07 | -2.1365E-07 | -2.3347E-09 | 2.6723E-09 | 7.3762E-11 | -2.6069E-11 | 9.2398E-15 | 1.2168E-14 | 2.4066E-15 | 3.4684E-16 |
| 10 | 0 | -6.068E-04 | 2.5933E-04 | -3.8924E-05 | -1.615E-06 | 1.2843E-07 | 2.3579E-07 | -3.7015E-08 | 7.8901E-11 | 2.5994E-10 | -1.1886E-11 | -1.9542E-14 | 2.3598E-16 | -1.0241E-17 | -5.0599E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8 | mm | 0.123 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.4 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.58 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the odd terms and those above A13 without their columns. They belong
  to surfaces 9 and 10: only then do rays at the edge of the opening meet the axis at the focus.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
