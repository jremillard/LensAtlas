# Zoom lens, 11 elements, 36.046 to 67.893 mm, f/4.62 to 5.76

- lens: US12748289B2/example-1
- source: US12748289B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.046 to 67.893
- f_number: 4.62 to 5.76
- half_field_deg: 38.9 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 11
elements and 2 aspheric surfaces. The focal length is 36.046 to 67.893 mm at f/4.62 to 5.76, with a
half field of 38.9 to 21.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.046 | 4.62 | 38.9 | 28.056 | 1.546 | 7.642 |
| 2 | 49.434 | 4.78 | 29.2 | 13.223 | 2.342 | 16.725 |
| 3 | 67.893 | 5.76 | 21.9 | 3.086 | 2.836 | 30.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.10435 | 1.15 | 1.80518 / 25.46 | element 1 |
| 2 | 29.85137 | 2.352 | air |  |
| 3 | 52.09331 | 1 | 1.58313 / 59.46 | element 2 |
| 4 | 22.56329 | 7.149 | air |  |
| 5 | infinity | 0.96 | 1.48749 / 70.39 | element 3 |
| 6 | 22.9374 | 5.04 | 1.91083 / 35.26 | element 4 |
| 7 | 101.46452 | d7 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 18.96999 | 7 | 1.497 / 81.61 | element 5 |
| 10 | -38.73407 | 3.487 | air |  |
| 11 | -14.21597 | 1.89 | 1.58313 / 59.46 | element 6, asphere |
| 12 | -28.12065 | 1.5 | air | asphere |
| 13 | -70.09062 | 0.86 | 1.51741 / 52.16 | element 7 |
| 14 | 16.7278 | 6.17 | 1.497 / 81.61 | element 8 |
| 15 | -16.7278 | d15 | air |  |
| 16 | 36.63948 | 0.85 | 1.6779 / 55.56 | element 9 |
| 17 | 22.7234 | 12.5 | air |  |
| 18 | -20.61508 | 0.85 | 1.64769 / 33.84 | element 10 |
| 19 | -41.33431 | d19 | air |  |
| 20 | infinity | 6.04 | 1.58144 / 40.75 | element 11 |
| 21 | -68.1929 | 19.092 | air |  |
| 22 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 1.9333299E-04 | -3.2634652E-06 | -1.3836702E-07 | 3.141274E-08 | -1.78773E-08 | 1.6054978E-09 | -2.495967E-11 |
| 12 | 0 | 2.093986E-04 | -2.7452878E-06 | -1.1927223E-07 | 2.9002318E-08 | -1.177491E-08 | 6.5535125E-10 | 1.0444752E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.046 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 22.09 | mm | 0.0884 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 49.434 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.09 | mm | 0.0884 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.893 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 22.09 | mm | 0.0884 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
