# Zoom lens, 17 elements, 12.36 to 97.98 mm, f/4.07 to 4.08

- lens: US10061106B2/example-17
- source: US10061106B2
- example: Example 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 97.98
- f_number: 4.07 to 4.08
- half_field_deg: 41.5 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 97.98 mm at f/4.07
to 4.08, with a half field of 41.5 to 6.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.07 | 41.5 | 0.75 | 36.27 | 2.47 | 4.96 | 12.51 |
| 2 | 34.63 | 4.08 | 16.88 | 24.75 | 13.05 | 10.8 | 12.34 | 12.08 |
| 3 | 97.98 | 4.08 | 6.07 | 53.6 | 1.3 | 21.04 | 12.8 | 11.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.583 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 67.801 | 7.15 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 61.858 | 4.97 | 1.497 / 81.54 | element 3 |
| 5 | 174.464 | d5 | air |  |
| 6 | 287.786 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 14.613 | 7.38 | air | asphere |
| 8 | -23.154 | 1 | 1.59282 / 68.63 | element 5 |
| 9 | 31.923 | 4.85 | 2.00069 / 25.46 | element 6 |
| 10 | -43.491 | 1.35 | air |  |
| 11 | -22.987 | 1.2 | 1.83481 / 42.71 | element 7 |
| 12 | -55.345 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 24.239 | 4.37 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -431.399 | 4.59 | air | asphere |
| 16 | 52.169 | 3.55 | 1.43875 / 94.93 | element 9 |
| 17 | -51.001 | 0.1 | air |  |
| 18 | 43.97 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.684 | 3.73 | 1.497 / 81.54 | element 11 |
| 20 | 46.399 | 1.1 | air |  |
| 21 | 25.066 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.519 | 4.99 | 1.58253 / 59.32 | element 13 |
| 23 | -71.142 | d23 | air | asphere |
| 24 | 110.789 | 0.9 | 1.83481 / 42.71 | element 14 |
| 25 | 11.274 | 3.07 | 1.8081 / 22.76 | element 15 |
| 26 | 17.325 | d26 | air |  |
| 27 | 30.229 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 21.475 | 9.15 | 1.51593 / 64.25 | element 17 |
| 29 | -32.812 | d29 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.25898E-07 | 4.22819E-08 | -8.98072E-11 | 1.00869E-13 | 0 |
| 7 | 0 | -1.8877E-05 | -6.85675E-09 | 2.53859E-10 | -1.95293E-12 | 2.06991E-14 |
| 14 | 0 | -1.05225E-05 | -1.99885E-08 | -3.857396E-11 | 3.6445E-13 | 0 |
| 15 | 0 | 1.05698E-05 | -3.47712E-08 | 7.58436E-11 | 0 | 0 |
| 23 | 0 | 7.69926E-06 | 8.54623E-10 | -3.49269E-11 | 0 | 0 |
| 29 | 0 | 2.6015E-06 | -5.8387E-08 | 1.49538E-10 | -3.65912E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 97.98 | mm | 0.392 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
