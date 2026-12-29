# Zoom lens, 6 elements, 24.7 to 46.8 mm, f/4.1 to 7.8

- lens: US5933284A/example-2
- source: US5933284A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 46.8
- f_number: 4.1 to 7.8
- half_field_deg: 34.6 to 20.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 24.7 to 46.8 mm at f/4.1 to 7.8, with a half field of 34.6 to 20.25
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
| 1 | 24.7 | 4.1 | 34.6 | 6.7 | 5.361863 |
| 2 | 33.9 | 5.6 | 26.8 | 3.48 | 14.217104 |
| 3 | 46.8 | 7.8 | 20.25 | 1.1 | 26.640031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.903 | 1.5 | 1.66672 / 48.3 | element 1 |
| 2 | 19.226 | 1.8 | air |  |
| 3 | -13.712 | 0.7 | 1.84666 / 23.8 | element 2 |
| 4 | -32.681 | 2.6 | air |  |
| 5 | 20.14 | 2 | 1.62299 / 58.2 | element 3 |
| 6 | -19.132 | 0.5 | air |  |
| 7 | -11.441 | 1.4 | 1.58913 / 61.2 | element 4, asphere |
| 8 | -9.098 | d8 | air | asphere |
| 9 | -24 | 2 | 1.492 / 57 | element 5, asphere |
| 10 | -24.659 | 4.96 | air | asphere |
| 11 | -7.089 | 1.1 | 1.72916 / 54.7 | element 6 |
| 12 | -17.364 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.47458E-04 | 2.26896E-06 | -1.18393E-06 | 6.56776E-08 |
| 8 | 0 | -1.59469E-04 | -3.79358E-06 | 5.38135E-08 | 7.64186E-09 |
| 9 | 0 | 1.61046E-04 | 6.09407E-06 | -2.69311E-07 | 3.57797E-09 |
| 10 | 0 | -2.73258E-05 | 2.33999E-06 | -1.30918E-07 | 1.3678E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 33.9 | mm | 0.136 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.2 | mm | 0.0568 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 46.8 | mm | 0.187 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.7 | mm | 0.107 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
