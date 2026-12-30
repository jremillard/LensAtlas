# Zoom lens, 14 elements, 3.985 to 90.863 mm, f/1.65 to 3.29

- lens: US9432585B2/embodiment-2
- source: US9432585B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.985 to 90.863
- f_number: 1.65 to 3.29
- half_field_deg: 39.01 to 1.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 3.985 to 90.863 mm at f/1.65 to 3.29, with a
half field of 39.01 to 1.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.985 | 1.649 | 39.01 | 1.25 | 57.521 | 11.72 | 4.841 | 2.19 |
| 2 | 18.993 | 2.755 | 9.24 | 34.04 | 24.732 | 2.013 | 8.535 | 8.203 |
| 3 | 90.863 | 3.295 | 1.96 | 52.491 | 6.28 | 1.22 | 8.276 | 9.255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.9 | 1.5 | 1.90366 / 31.32 | element 1 |
| 2 | 57.87 | 9.5 | 1.497 / 81.608 | element 2 |
| 3 | 2760 | 0.15 | air |  |
| 4 | 64.4 | 7.13 | 1.59282 / 68.63 | element 3 |
| 5 | 764 | 0.15 | air |  |
| 6 | 66.4 | 4.18 | 1.8042 / 46.503 | element 4 |
| 7 | 153 | d7 | air |  |
| 8 | 300 | 1.2 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 11.515 | 7.21 | air | asphere |
| 10 | -20 | 0.6 | 1.881 / 40.14 | element 6 |
| 11 | -750 | 0.5 | air |  |
| 12 | 55 | 3.7 | 1.92286 / 20.88 | element 7 |
| 13 | -24 | 0.6 | 1.7725 / 49.624 | element 8 |
| 14 | -278 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 15.212 | 3 | 1.68893 / 31.161 | element 9, asphere |
| 17 | 53.844 | 4.8 | air | asphere |
| 18 | 49.56 | 0.7 | 1.92119 / 23.96 | element 10 |
| 19 | 15.53 | 2.1 | air |  |
| 20 | 21.117 | 3.5 | 1.4971 / 81.56 | element 11, asphere |
| 21 | -24.9 | 0.75 | 1.71736 / 29.5 | element 12 |
| 22 | -38.24 | d22 | air |  |
| 23 | 24.524 | 4 | 1.4971 / 81.56 | element 13, asphere |
| 24 | -14.9 | 0.6 | 1.58144 / 40.89 | element 14 |
| 25 | -36.8 | d25 | air |  |
| 26 | infinity | 2.345 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 17.2 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.14751E-05 | -1.70919E-07 | 2.94821E-10 | 0 |
| 9 | 0 | 2.16528E-05 | 1.07398E-07 | 1.17826E-10 | -1.13279E-11 |
| 16 | 0 | -1.92619E-05 | -5.76624E-08 | 4.96538E-12 | 0 |
| 17 | 0 | -9.14592E-06 | 5.88703E-09 | 2.43982E-10 | 0 |
| 20 | 0 | -2.75891E-05 | 0 | 0 | 0 |
| 23 | 0 | -4.89691E-06 | -3.09128E-08 | 1.48587E-09 | -1.1117E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.985 | mm | 0.0159 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 18.993 | mm | 0.076 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 90.863 | mm | 0.363 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
