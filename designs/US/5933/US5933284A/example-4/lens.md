# Zoom lens, 6 elements, 24.7 to 58.5 mm, f/4.1 to 9.6

- lens: US5933284A/example-4
- source: US5933284A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 58.5
- f_number: 4.1 to 9.6
- half_field_deg: 34.45 to 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 24.7 to 58.5 mm at f/4.1 to 9.6, with a half field of 34.45 to 16.4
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
| 1 | 24.7 | 4.1 | 34.45 | 7.86 | 5.662305 |
| 2 | 37.9 | 6.3 | 24.15 | 3.94 | 17.930604 |
| 3 | 58.5 | 9.6 | 16.4 | 1.36 | 37.049672 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.072 | 1.5 | 1.67003 / 47.3 | element 1 |
| 2 | 37.909 | 1.8 | air |  |
| 3 | -14.205 | 0.7 | 1.84666 / 23.8 | element 2 |
| 4 | -31.218 | 2.6 | air |  |
| 5 | 59.608 | 2 | 1.62299 / 58.2 | element 3, asphere |
| 6 | -18.658 | 0.5 | air |  |
| 7 | -11.855 | 1.4 | 1.58913 / 61.2 | element 4 |
| 8 | -7.575 | d8 | air | asphere |
| 9 | -23.787 | 2 | 1.492 / 57 | element 5, asphere |
| 10 | -20.949 | 4.24 | air | asphere |
| 11 | -7.253 | 1.1 | 1.72916 / 54.7 | element 6 |
| 12 | -21.69 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.00017687 | -4.8835E-04 | -9.083E-06 | -5.4387E-07 | -2.2684E-08 | 3.9712E-11 |
| 8 | 0.0023831 | -9.9755E-05 | -3.4756E-06 | -2.7334E-07 | -8.4197E-09 | 3.9712E-11 |
| 9 | -0.0079755 | 2.1168E-04 | 5.5528E-06 | -3.0588E-08 | -2.7413E-09 | 3.9712E-11 |
| 10 | -0.00092311 | 1.7117E-05 | 3.0219E-06 | -5.194E-08 | -4.4301E-10 | -9.4458E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 37.9 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.9 | mm | 0.0716 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.234 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.1 | mm | 0.148 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
