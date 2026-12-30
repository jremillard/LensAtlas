# Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2

- lens: US5721643A/embodiment-3
- source: US5721643A
- example: Embodiment 3, in text.md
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
| 1 | 30.8 | 3.6 | not given | 2.241 | 15.21 | 5.616762 |
| 2 | 80 | 7.4 | not given | 24.697 | 5.718 | 35.349872 |
| 3 | 117 | 10.2 | not given | 30.171 | 3.33 | 56.981446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.347 | 3.3 | 1.834 / 37.34 | element 1 |
| 2 | -34.775 | 0.1 | air |  |
| 3 | 122.277 | 4.8 | 1.48749 / 70.44 | element 2 |
| 4 | -28.54 | d4 | air |  |
| 5 | 14.242 | 1.75 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 12.378 | 1.95 | air | asphere |
| 7 | -70.993 | 6.25 | 1.48749 / 70.44 | element 4 |
| 8 | -11.078 | d8 | air |  |
| 9 | -42 | 3.85 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -16.528 | 1.65 | air | asphere |
| 11 | -11.35 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | 273.334 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -1.5943E-04 | 0 | -4.8147E-06 | 0 | -1.1688E-09 | 0 | 2.3419E-10 | 0 | -2.296E-11 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | -9.7377E-05 | 0 | -7.5056E-06 | 0 | 9.6763E-08 | 0 | -1.5924E-09 | 0 | -1.843E-11 | 0 | 0 | 0 | 0 |
| 9 | 0 | -6.4739E-04 | 4.3159E-04 | -1.0893E-04 | 1.3437E-05 | 2.9826E-07 | -2.1444E-07 | -2.3491E-09 | 2.6706E-09 | 7.3038E-11 | -2.6216E-11 | 9.1222E-15 | 1.2488E-14 | 2.4048E-15 | 1.7586E-15 |
| 10 | 0 | -7.1805E-04 | 2.7369E-04 | -4.0566E-05 | -1.7442E-06 | 1.2331E-07 | 2.2604E-07 | -3.6455E-08 | 1.7169E-10 | 2.6468E-10 | -1.3134E-11 | -2.3717E-14 | 1.2153E-14 | 0 | 3.4663E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8 | mm | 0.123 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 117 | mm | 0.58 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the odd terms and those above A13 without their columns. They belong
  to surfaces 9 and 10: only then do rays at the edge of the opening meet the axis at the focus.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
