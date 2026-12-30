# Zoom lens, 11 elements, 36.55 to 200.151 mm, f/3.52 to 12.61

- lens: US6094313A/example-2
- source: US6094313A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 36.55 to 200.151
- f_number: 3.52 to 12.61
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
4 aspheric surfaces. The focal length is 36.55 to 200.151 mm at f/3.52 to 12.61. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.55 | 3.52 | not given | 1.41703 | 4.93941 | 19.04854 | 8.577019 |
| 2 | 38.9 | 3.64 | not given | 3.25 | 4.93941 | 18.13145 | 9.866436 |
| 3 | 85.7945 | 6.17 | not given | 17.22 | 3.85795 | 7.96233 | 38.041131 |
| 4 | 176.1791 | 11.18 | not given | 22.77715 | 3.28381 | 2.124 | 93.493237 |
| 5 | 200.1506 | 12.61 | not given | 23.08225 | 3.17553 | 1.45 | 109.106453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.75595 | 1.45 | 1.7495 / 35.3 | element 1 |
| 2 | -81.60634 | 0.1 | air |  |
| 3 | 1366.43229 | 3.6 | 1.497 / 81.6 | element 2 |
| 4 | -42.87094 | 0.1 | air |  |
| 5 | 26.03176 | 3.5 | 1.497 / 81.6 | element 3 |
| 6 | 54.32586 | d6 | air |  |
| 7 | -40.33227 | 1.2 | 1.744 / 44.8 | element 4 |
| 8 | 16.97173 | 1.05 | air |  |
| 9 | 26.07554 | 2.65 | 1.84666 / 23.8 | element 5 |
| 10 | -43.90229 | d10 | air | asphere |
| 11 | infinity | 0.75 | air | stop |
| 12 | 204.25358 | 3.45 | 1.48749 / 70.2 | element 6 |
| 13 | -11.38989 | 0.1 | air | asphere |
| 14 | -13.73086 | 1.2 | 1.801 / 35 | element 7 |
| 15 | 11.29168 | 7.5 | 1.6516 / 58.5 | element 8 |
| 16 | -93.46173 | 1.534 | air | asphere |
| 17 | 344.96551 | 3.5 | 1.6779 / 55.3 | element 9 |
| 18 | -15.82079 | d18 | air |  |
| 19 | -42.07497 | 3.6 | 1.84666 / 23.8 | element 10 |
| 20 | -19.64084 | 1.128 | air |  |
| 21 | -15.40855 | 1.6 | 1.7725 / 49.6 | element 11, asphere |
| 22 | 56.68411 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.09596E-06 | 1.11174E-07 | -3.08077E-09 | 3.34129E-11 |
| 13 | 0 | 6.92497E-05 | 5.57752E-07 | -7.05724E-09 | 1.48072E-10 |
| 16 | 0 | 6.85988E-06 | 4.6736E-08 | -2.20779E-09 | 7.73062E-12 |
| 21 | 0 | 2.5779E-05 | 7.8006E-08 | -1.5033E-10 | 1.7915E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.55 | mm | 0.146 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 38.9 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 85.7945 | mm | 0.343 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 176.1791 | mm | 0.705 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 200.1506 | mm | 0.801 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 10, 18 of the patent change from position to position. The zoom range
  is 38.9 to 176.18 mm, positions 2 to 4. Positions 1 and 5 are the extended ends that the patent
  adds.
