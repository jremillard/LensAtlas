# Zoom lens, 5 elements, 39.3 to 130.8 mm, f/4.5 to 10.3

- lens: US5777800A/example-6
- source: US5777800A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 130.8
- f_number: 4.5 to 10.3
- half_field_deg: 28.2 to 9.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 39.3 to 130.8 mm at f/4.5 to 10.3, with a half field of 28.2 to 9.35
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.5 | 28.2 | 20 | 7.410547 |
| 2 | 71 | 6.8 | 16.75 | 9.97 | 35.984243 |
| 3 | 130.8 | 10.3 | 9.35 | 4.3 | 89.876046 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 79.072 | 1.2 | air |  |
| 3 | 21.126 | 2 | 1.583 / 30 | element 2, asphere |
| 4 | 20.389 | 3.87 | air | asphere |
| 5 | 188.582 | 6 | 1.51633 / 64.1 | element 3 |
| 6 | -13.697 | d6 | air |  |
| 7 | -88.106 | 4.5 | 1.497 / 56 | element 4, asphere |
| 8 | -21.508 | 3.45 | air | asphere |
| 9 | -11.562 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | -128.347 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.400167 | -1.22951E-04 | -2.2575E-06 | 3.06558E-09 | 0 | 0 |
| 4 | -0.0329757 | -4.28967E-05 | -2.26073E-06 | 1.53807E-08 | 0 | 0 |
| 7 | 72.5 | 4.23788E-05 | -2.59511E-07 | 1.48436E-08 | -1.96759E-10 | 8.66872E-13 |
| 8 | 0.640464 | -2.26078E-05 | -1.26874E-07 | -1.29819E-09 | 2.18638E-11 | -4.30313E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.9 | mm | 0.144 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 130.8 | mm | 0.523 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.7 | mm | 0.359 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
