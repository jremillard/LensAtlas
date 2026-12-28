# Zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.07

- lens: US10061106B2/example-2
- source: US10061106B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98.01
- f_number: 4.07
- half_field_deg: 41.52 to 6.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 98.01 mm at f/4.07,
with a half field of 41.52 to 6.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.07 | 41.525 | 0.64 | 35.84 | 2.44 | 5.59 |
| 2 | 34.63 | 4.07 | 16.85 | 24.35 | 12.97 | 10.16 | 12.92 |
| 3 | 98.01 | 4.07 | 6.045 | 53.29 | 1.3 | 19.66 | 12.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.076 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 66.463 | 7.23 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 60.017 | 5.04 | 1.497 / 81.54 | element 3 |
| 5 | 165.389 | d5 | air |  |
| 6 | 150.938 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 13.667 | 7.35 | air | asphere |
| 8 | -21.491 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 31.144 | 4.13 | 2.00069 / 25.46 | element 6 |
| 10 | -42.582 | 1.17 | air |  |
| 11 | -22.083 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -49.886 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.726 | 4.23 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -416.167 | 4.15 | air | asphere |
| 16 | 52.017 | 3.48 | 1.497 / 81.54 | element 9 |
| 17 | -52.017 | 0.5 | air |  |
| 18 | 66 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.75 | 3.81 | 1.497 / 81.54 | element 11 |
| 20 | 62.829 | 1.2 | air |  |
| 21 | 23.802 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.322 | 5.17 | 1.58253 / 59.32 | element 13 |
| 23 | -56.874 | d23 | air | asphere |
| 24 | 154.658 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11.055 | 3.48 | 1.80809 / 22.76 | element 15 |
| 26 | 17.5 | d26 | air |  |
| 27 | 30 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 20.354 | 10 | 1.51593 / 64.25 | element 17 |
| 29 | -31.081 | 11.35 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -5.71018E-06 | 8.04156E-08 | -2.16056E-10 | 2.98312E-13 | 5E-17 | 0 |
| 7 | 0 | -2.80152E-05 | 3.52486E-08 | -1.99144E-09 | 5.01593E-11 | -5.0769E-13 | 1.99802E-15 |
| 14 | 0 | -7.30206E-06 | -5.47006E-08 | 8.97192E-11 | -2.64931E-13 | 0 | 0 |
| 15 | 0 | 1.56126E-05 | -7.2535E-08 | 2.12984E-10 | -7.4671E-13 | 0 | 0 |
| 23 | 0 | 1.04497E-05 | 6.73868E-09 | -3.08576E-11 | 0 | 0 | 0 |
| 29 | 0 | 4.07614E-06 | -7.27569E-08 | 2.16624E-10 | -5.77199E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 98.01 | mm | 0.392 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
