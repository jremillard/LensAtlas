# Zoom lens, 9 elements, 3.45 to 9.82 mm, f/2.45 to 4.77

- lens: US9291799B2/example-2
- source: US9291799B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.45 to 9.82
- f_number: 2.45 to 4.77
- half_field_deg: 34.2 to 12.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 9 aspheric surfaces. The focal
length is 3.45 to 9.82 mm at f/2.45 to 4.77, with a half field of 34.2 to 12.57 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.45 | 2.45 | 34.205 | 7.11 | 1.64 | 1.3 |
| 2 | 5.81 | 3.51 | 20.915 | 4.1 | 1.01 | 4.94 |
| 3 | 9.82 | 4.77 | 12.575 | 0.78 | 2.03 | 7.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.4 | 1.73007 / 51.7 | element 1 |
| 2 | 3.207 | 1.17 | air | asphere |
| 3 | infinity | 4.65 | 1.883 / 40.8 |  |
| 4 | infinity | 0.22 | air |  |
| 5 | 9.212 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 14.649 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 3.398 | 1.85 | 1.55337 / 70.47 | element 3, asphere |
| 9 | -13.211 | 0.1 | air | asphere |
| 10 | 14.756 | 1.53 | 1.49737 / 81.45 | element 4 |
| 11 | -9.224 | 0.4 | 1.9107 / 34.62 | element 5 |
| 12 | 3.15 | 0.22 | air |  |
| 13 | 3.356 | 1.06 | 1.53367 / 55.82 | element 6, asphere |
| 14 | -5.762 | d14 | air | asphere |
| 15 | -12.426 | 0.79 | 1.53367 / 55.82 | element 7 |
| 16 | -4.493 | 0.43 | air | asphere |
| 17 | -3.051 | 0.4 | 1.53367 / 55.82 | element 8, asphere |
| 18 | 23.74 | d18 | air |  |
| 19 | 10.346 | 0.84 | 1.63493 / 23.9 | element 9, asphere |
| 20 | -14.948 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.179 | -2.62914E-03 | -4.45919E-05 | -1.63156E-05 |
| 8 | -2.205 | 4.87045E-03 | -1.82169E-04 | 0 |
| 9 | -3.559 | 6.08844E-04 | -1.12952E-04 | 0 |
| 13 | 0 | -4.24897E-03 | -3.38158E-04 | 0 |
| 14 | -5 | -2.77515E-03 | 1.10596E-04 | 0 |
| 16 | 0 | -7.19754E-03 | -9.93372E-04 | 0 |
| 17 | 0 | -7.64145E-03 | -9.4826E-04 | 0 |
| 19 | 0 | -1.18464E-03 | 4.52097E-05 | 0 |
| 20 | 0 | 5E-04 | 1E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.45 | mm | 0.0138 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 5.81 | mm | 0.0232 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 9.82 | mm | 0.0393 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
