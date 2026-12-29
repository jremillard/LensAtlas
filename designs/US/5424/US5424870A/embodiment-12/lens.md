# Zoom lens, 8 elements, 36 to 101.9 mm, f/4.1 to 7.9

- lens: US5424870A/embodiment-12
- source: US5424870A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.9
- f_number: 4.1 to 7.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 6 aspheric surfaces. The focal length is 36 to 101.9 mm at f/4.1 to 7.9. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 2.5 | 13.726 | 7.058924 |
| 2 | 60.6 | 5.9 | not given | 9.281 | 7.281 | 22.185666 |
| 3 | 101.9 | 7.9 | not given | 17.762 | 2.188 | 42.710215 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.249 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 34.554 | 0.6 | air | asphere |
| 3 | 19.472 | 4.8 | 1.4931 / 83.58 | element 2 |
| 4 | 111.288 | d4 | air |  |
| 5 | 159.975 | 1.563 | 1.72 / 54.71 | element 3, asphere |
| 6 | 9.346 | 1.875 | 1.67339 / 29.25 | element 4 |
| 7 | 14.707 | 3.188 | air | asphere |
| 8 | 23.35 | 1.438 | 1.8335 / 21 | element 5 |
| 9 | 16.949 | 4.8 | 1.51728 / 69.43 | element 6 |
| 10 | -10.609 | d10 | air | asphere |
| 11 | -45.439 | 3.8 | 1.84666 / 23.82 | element 7, asphere |
| 12 | -29.178 | 3.45 | air |  |
| 13 | -11.467 | 1.4 | 1.6968 / 56.47 | element 8, asphere |
| 14 | -602.199 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.3302E-06 | 1.2235E-08 | -1.154E-10 | 6.1206E-13 | -8.6584E-16 |
| 5 | 0 | -1.0669E-04 | 6.5794E-08 | -3.0297E-09 | 1.5488E-11 | -6.8127E-15 |
| 7 | 0 | 1.9502E-05 | 1.968E-06 | 1.7264E-08 | 4.4428E-11 | 1.5766E-13 |
| 10 | 0 | 1.5471E-05 | -2.2086E-07 | -8.5577E-09 | 1.2778E-11 | 1.2024E-13 |
| 11 | 0 | 3.2553E-05 | -4.55E-07 | 9.8117E-09 | -9.6691E-11 | 4.5863E-13 |
| 13 | 0 | 5.1933E-05 | 1.3297E-07 | 3.0177E-09 | -1.8782E-11 | 1.3524E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
