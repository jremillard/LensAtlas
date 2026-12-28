# Telephoto lens, 21 elements, 85.06 mm, f/2.7

- lens: US9405107B2/example-3
- source: US9405107B2
- example: Example 3, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.06
- f_number: 2.7
- half_field_deg: 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
21 elements and one aspheric surface. The focal length is 85.06 mm at f/2.7, with a half field of
10.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.2238 | 3.2 | 1.8061 / 40.92 | element 1 |
| 2 | 78.1021 | 15 | 1.497 / 81.54 | element 2 |
| 3 | -1062.4336 | 17.5 | air |  |
| 4 | 116.1569 | 3.2 | 1.80518 / 25.42 | element 3 |
| 5 | 83.9701 | 11.61 | 1.497 / 81.54 | element 4 |
| 6 | 3809.4857 | 0.5 | air |  |
| 7 | 126.7708 | 6.79 | 1.497 / 81.54 | element 5 |
| 8 | 792.2425 | 6.03 | air |  |
| 9 | -198.1716 | 2.5 | 1.51633 / 64.14 | element 6, asphere |
| 10 | 85.0071 | 3.94 | air |  |
| 11 | -734.9383 | 6.14 | 1.80518 / 25.42 | element 7 |
| 12 | -62.7447 | 2.5 | 1.6727 / 32.1 | element 8 |
| 13 | 4589.378 | 2.6 | air |  |
| 14 | 534.0935 | 2 | 1.6968 / 55.53 | element 9 |
| 15 | 28.4821 | 5.01 | 1.80518 / 25.42 | element 10 |
| 16 | 63.1974 | 4.06 | air |  |
| 17 | -80.3434 | 1.7 | 1.804 / 46.58 | element 11 |
| 18 | 214.331 | 56.63 | air |  |
| 19 | 173.7754 | 4.15 | 1.71299 / 53.87 | element 12 |
| 20 | -153.2429 | 0.2 | air |  |
| 21 | 55.7735 | 5.63 | 1.71299 / 53.87 | element 13 |
| 22 | 1258.0362 | 0.2 | air |  |
| 23 | 38.2619 | 9 | 1.497 / 81.54 | element 14 |
| 24 | -191.3425 | 1.7 | 1.8 / 29.84 | element 15 |
| 25 | 42.1811 | 6.18 | air |  |
| 26 | infinity | 13.69 | air | stop |
| 27 | 147.2817 | 2.62 | 1.80518 / 25.42 | element 16 |
| 28 | 37.6155 | 9.57 | air |  |
| 29 | 58.3242 | 10.27 | 1.84139 / 24.56 | element 17 |
| 30 | -39.0751 | 1.09 | air |  |
| 31 | -36.1296 | 1.5 | 1.804 / 46.58 | element 18 |
| 32 | 1285.3252 | 0.2 | air |  |
| 33 | 41.7666 | 8.24 | 1.497 / 81.54 | element 19 |
| 34 | -12319.0027 | 1.7 | 1.84666 / 23.78 | element 20 |
| 35 | 35.7876 | 12.26 | air |  |
| 36 | 38.3322 | 6.93 | 1.48749 / 70.23 | element 21 |
| 37 | -441.1128 | 28.5 | air |  |
| 38 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 39 | infinity | 5.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 9 | -148.83606 | -2.3436467E-06 | 2.4106442E-08 | 2.0839905E-09 | 1.949685E-11 | -2.6626023E-12 | -6.1340985E-14 | 4.5217422E-16 |

| surface | A11 | A12 |
|---|---|---|
| 9 | 2.0648197E-16 | -4.3936729E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.06 | mm | 0.34 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
