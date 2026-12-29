# Zoom lens, 6 elements, 25.5 to 48.6 mm, f/3.62 to 5.77

- lens: US5644434A/embodiment-6
- source: US5644434A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 48.6
- f_number: 3.62 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolata Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 25.5 to 48.6 mm at f/3.62 to 5.77. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.62 | not given | 16.5 | 9.27 | 11.462867 |
| 2 | 39.6 | 5 | not given | 7 | 5.168 | 24.151331 |
| 3 | 48.6 | 5.77 | not given | 2.5 | 3.998 | 30.725687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -549.094 | 0.889 | 1.6935 / 50.29 | element 1 |
| 2 | 15.252 | 1.005 | air |  |
| 3 | 16.318 | 5 | 1.807 / 39.79 | element 2 |
| 4 | 40.091 | d4 | air | asphere |
| 5 | 33.286 | 2.505 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 19.28 | 0.557 | air | asphere |
| 7 | 29.681 | 3.74 | 1.48749 / 70.44 | element 4 |
| 8 | -9.138 | d8 | air |  |
| 9 | -83.576 | 2.976 | 1.54072 / 47.22 | element 5, asphere |
| 10 | -22.287 | 4.065 | air |  |
| 11 | -8.508 | 0.889 | 1.48749 / 70.44 | element 6 |
| 12 | 1585.162 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -5.8622E-06 | 0 | 5.5777E-08 | 0 | -7.8973E-10 | 0 |
| 5 | 0 | 0 | -5.988E-04 | 0 | -4.0485E-06 | 0 | -4.3447E-08 | 0 |
| 6 | 0 | 0 | -4.5665E-04 | 0 | -1.0128E-06 | 0 | 4.2417E-08 | 0 |
| 9 | 0 | 7.0892E-05 | 6.0642E-05 | -1.8549E-06 | -1.2151E-07 | -5.9251E-08 | 5.4404E-08 | -7.1229E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 4 | 2.364E-12 | 0 | 0 |
| 5 | -3.1201E-10 | 0 | 0 |
| 6 | 3.6281E-10 | 0 | 0 |
| 9 | 1.5165E-10 | 2.5685E-14 | 3.9647E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 39.6 | mm | 0.158 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
