# Zoom lens, 17 elements, 7.35 to 34.568 mm, f/2.75 to 3.86

- lens: US6718132B2/example-6
- source: US6718132B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.35 to 34.568
- f_number: 2.75 to 3.86
- half_field_deg: 32.32 to 7.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus and portable
information terminal apparatus". It has 17 elements and 7 aspheric surfaces. The focal length is
7.35 to 34.568 mm at f/2.75 to 3.86, with a half field of 32.32 to 7.66 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.35 | 2.752 | 32.319 | 1 | 11.25 | 6.82 | 4.618 | 2.252 |
| 2 | 16.172 | not given | not given | 6.115 | 6.135 | 2.251 | 8.827 | 2.612 |
| 3 | 34.568 | 3.861 | 7.661 | 11.262 | 0.988 | 1.019 | 10.512 | 2.159 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.201 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.353 | 2.261 | 1.62041 / 60.3 | element 2 |
| 3 | 106.637 | 0.1 | air |  |
| 4 | 19.454 | 0.04 | 1.5194 / 52.1 | element 3, asphere |
| 5 | 19.967 | 2.753 | 1.72916 / 54.7 | element 4 |
| 6 | -144.88 | d6 | air |  |
| 7 | -101.235 | 0.04 | 1.5194 / 52.1 | element 5, asphere |
| 8 | -159.978 | 0.8 | 1.834 / 37.3 | element 6 |
| 9 | 6.883 | 2.324 | air |  |
| 10 | -12.356 | 0.8 | 1.48749 / 70.4 | element 7 |
| 11 | 9.176 | 1.806 | 1.80518 / 25.5 | element 8 |
| 12 | 564.525 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 17.798 | 0.04 | 1.5194 / 52.1 | element 9, asphere |
| 15 | 17.361 | 1.217 | 1.48749 / 70.4 | element 10 |
| 16 | 106.313 | d16 | air |  |
| 17 | 8.66 | 0.04 | 1.5194 / 52.1 | element 11, asphere |
| 18 | 9.6 | 2.651 | 1.48749 / 70.4 | element 12 |
| 19 | -61.154 | 0.1 | air |  |
| 20 | 14.254 | 2.704 | 1.58913 / 61.3 | element 13, asphere |
| 21 | -12.07 | 0.1 | air | asphere |
| 22 | -68.163 | 2.13 | 1.7725 / 49.6 | element 14 |
| 23 | -7.65 | 0.8 | 1.8061 / 33.3 | element 15 |
| 24 | 5.772 | d24 | air |  |
| 25 | 12.018 | 0.08 | 1.5194 / 52.1 | element 16, asphere |
| 26 | 11.29 | 2.856 | 1.48749 / 70.4 | element 17 |
| 27 | -36.271 | d27 | air |  |
| 28 | infinity | 0.927 | 1.54892 / 69.3 |  |
| 29 | infinity | 0.8 | air |  |
| 30 | infinity | 0.5 | 1.5 / 64 |  |
| 31 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.35429 | -9.11747E-06 | -6.29514E-08 | 4.31692E-10 | -2.93982E-12 |
| 7 | 0 | 9.05116E-05 | -1.72172E-06 | 2.31258E-08 | -2.95845E-10 |
| 14 | -3.9491 | 6.95288E-05 | -5.39196E-06 | 3.34741E-07 | -8.93753E-09 |
| 17 | -1.05943 | -6.869E-07 | 9.45894E-07 | -1.59002E-07 | 1.20429E-09 |
| 20 | -2.10346 | -5.0281E-05 | 2.48786E-06 | -2.4259E-08 | 3.14395E-09 |
| 21 | -4.43306 | 1.05935E-04 | -2.411E-07 | -1.3786E-07 | 3.94068E-09 |
| 25 | -0.02729 | 8.55632E-05 | 2.14341E-06 | -1.06558E-07 | 1.59037E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.35 | mm | 0.0294 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 16.172 | mm | 0.0647 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 34.568 | mm | 0.138 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
