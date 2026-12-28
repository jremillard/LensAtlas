# Zoom lens, 6 elements, 5.1 to 21.93 mm, f/2.59 to 5.96

- lens: US7957070B2/embodiment-6
- source: US7957070B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 21.93
- f_number: 2.59 to 5.96
- half_field_deg: 38.85 to 9.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 5.1 to 21.93 mm at f/2.59 to 5.96, with a half field of
38.85 to 9.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.59 | 38.85 | 16.63 | 4.6 | 2.999 |
| 2 | 10.58 | 3.64 | 19.97 | 5.672 | 10.211 | 3.109 |
| 3 | 21.93 | 5.96 | 9.76 | 0.88 | 22.308 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.861 | 0.856 | 1.83441 / 37.285 | element 1, asphere |
| 2 | 6.216 | 1.44 | air | asphere |
| 3 | 11.506 | 1.676 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 27.509 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.066 | 1.599 | 1.6935 / 53.201 | element 3, asphere |
| 7 | -18.57 | 0.1 | air | asphere |
| 8 | 20.914 | 1.508 | 1.8484 / 42.337 | element 4 |
| 9 | -5.878 | 0.4 | 1.68893 / 31.161 | element 5 |
| 10 | 4.322 | d10 | air | asphere |
| 11 | 38.25 | 1.614 | 1.58313 / 59.461 | element 6 |
| 12 | -14.779 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.044 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 20 | -5.77098E-04 | 2.16778E-05 | -3.67842E-07 | 2.26605E-09 |
| 2 | -0.630061 | -3.61688E-04 | -4.54523E-06 | 9.54388E-07 | -1.9289E-08 |
| 3 | 0.582719 | 1.81106E-04 | -1.66087E-05 | 6.07038E-07 | -7.79703E-09 |
| 6 | 0.742552 | -1.46402E-03 | -7.77951E-05 | -1.38619E-06 | -1.22583E-06 |
| 7 | -18.9121 | -3.24238E-04 | -5.71526E-05 | -6.62005E-06 | -4.42598E-07 |
| 10 | 0 | 2.0465E-04 | 8.23001E-05 | 0 | 0 |
| 12 | 4.10525 | 7.18035E-04 | -2.0675E-05 | 7.96198E-07 | -1.05179E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 10.58 | mm | 0.0423 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 21.93 | mm | 0.0877 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
