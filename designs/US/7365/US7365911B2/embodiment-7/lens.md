# Zoom lens, 11 elements, 6.41 to 30.4 mm

- lens: US7365911B2/embodiment-7
- source: US7365911B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.41 to 30.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 4 aspheric surfaces. The focal length is 6.41 to 30.4 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.41 | not given | not given | 0.6 | 10.51 | 7.021 | 6.601 | 2.5 | 0.620471 |
| 2 | 14 | not given | not given | 5.771 | 5.34 | 3.873 | 7.359 | 4.891 | 0.613308 |
| 3 | 30.4 | not given | not given | 9.71 | 1.4 | 0.7 | 1.5 | 13.922 | 0.645098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.843 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 16.202 | 2.18 | air |  |
| 3 | infinity | 12.22 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 32.823 | 2.08 | 1.497 / 81.6 | element 2 |
| 6 | -23.648 | 0.2 | air |  |
| 7 | 16.68 | 1.52 | 1.65844 / 50.9 | element 3 |
| 8 | 158.882 | d8 | air |  |
| 9 | -66.087 | 0.5 | 1.804 / 46.6 | element 4 |
| 10 | 9.411 | 0.96 | air |  |
| 11 | -28.014 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 7.334 | 1.33 | 1.92286 / 20.9 | element 6 |
| 13 | 27.616 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 8.85 | 1.09 | 1.58913 / 61.2 | element 7, asphere |
| 16 | 20.861 | d16 | air |  |
| 17 | 6.335 | 1.29 | 1.497 / 81.6 | element 8 |
| 18 | 9.86 | 2.43 | 1.84666 / 23.8 | element 9 |
| 19 | 4.597 | 2.85 | 1.58913 / 61.2 | element 10 |
| 20 | 71.896 | d20 | air | asphere |
| 21 | 11.242 | 1.23 | 1.607 / 27 | element 11, asphere |
| 22 | 8.199 | d22 | air | asphere |
| 23 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -0.00017365 | -4.2916e-06 | 7.8475e-07 | -4.8037e-08 |
| 20 | 0 | 0.00099658 | 3.396e-05 | -6.7027e-07 | 1.3059e-07 |
| 21 | 0 | -0.0003032 | -7.3575e-06 | 8.4197e-07 | -6.1989e-08 |
| 22 | 0 | -0.00035409 | 7.7622e-07 | 3.9783e-07 | -7.9665e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41 | mm | 0.0256 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.5 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 30.4 | mm | 0.122 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 14. It is surface 14 here, so
  the later surfaces have a number that is higher by one than in the patent.
