# Zoom lens, 6 elements, 24.7 to 46.8 mm, f/4.1 to 7.8

- lens: US5933284A/example-3
- source: US5933284A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 46.8
- f_number: 4.1 to 7.8
- half_field_deg: 34.55 to 20.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 24.7 to 46.8 mm at f/4.1 to 7.8, with a half field of 34.55 to 20.1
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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.1 | 34.55 | 6.96 | 5.37643 |
| 2 | 34 | 5.6 | 26.45 | 3.71 | 14.003725 |
| 3 | 46.8 | 7.8 | 20.1 | 1.36 | 25.824134 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.129 | 1.5 | 1.66672 / 48.3 | element 1 |
| 2 | 24.826 | 1.8 | air |  |
| 3 | -14.829 | 0.7 | 1.84666 / 23.8 | element 2 |
| 4 | -41.122 | 2.6 | air |  |
| 5 | 26.799 | 2 | 1.62299 / 58.2 | element 3 |
| 6 | -25.812 | 0.5 | air |  |
| 7 | -14.699 | 1.4 | 1.58913 / 61.2 | element 4, asphere |
| 8 | -9.163 | d8 | air | asphere |
| 9 | -25.932 | 2 | 1.492 / 57 | element 5, asphere |
| 10 | -20.526 | 4.24 | air | asphere |
| 11 | -7.322 | 1.1 | 1.72916 / 54.7 | element 6 |
| 12 | -23.179 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.00031447 | -6.4514E-04 | -7.9859E-06 | -7.5788E-07 | 3.4274E-08 |
| 8 | 0.0050353 | -3.4696E-04 | -7.8693E-06 | 5.3257E-09 | 8.935E-10 |
| 9 | 0.0001911 | 1.4525E-04 | 4.4699E-06 | -7.834E-08 | 1.7827E-09 |
| 10 | 0.00063422 | -3.1335E-05 | 7.5519E-07 | -7.4456E-08 | 1.2366E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14 | mm | 0.056 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 46.8 | mm | 0.187 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.8 | mm | 0.103 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
