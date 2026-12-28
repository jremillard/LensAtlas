# Zoom lens, 9 elements, 3.4 to 9.69 mm, f/2.4 to 4.65

- lens: US9291799B2/example-1
- source: US9291799B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 9.69
- f_number: 2.4 to 4.65
- half_field_deg: 34.64 to 12.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 8 aspheric surfaces. The focal
length is 3.4 to 9.69 mm at f/2.4 to 4.65, with a half field of 34.64 to 12.73 degrees. The table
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
| 1 | 3.4 | 2.4 | 34.64 | 7.11 | 1.71 | 1.3 |
| 2 | 5.75 | 3.44 | 21.1 | 4.11 | 1 | 5.01 |
| 3 | 9.69 | 4.65 | 12.735 | 0.76 | 1.9 | 7.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.4 | 1.72903 / 54.04 | element 1 |
| 2 | 3.273 | 1.18 | air | asphere |
| 3 | infinity | 4.65 | 1.883 / 40.8 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | 9.122 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 14.157 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 3.742 | 1.8 | 1.55332 / 71.68 | element 3, asphere |
| 9 | -16.985 | 0.32 | air | asphere |
| 10 | 10.438 | 1.27 | 1.497 / 81.54 | element 4 |
| 11 | -5.421 | 0.4 | 1.91082 / 35.25 | element 5 |
| 12 | 6.392 | 0.4 | air |  |
| 13 | 7.697 | 1 | 1.53367 / 55.82 | element 6 |
| 14 | -5.586 | d14 | air | asphere |
| 15 | -19.471 | 1 | 1.53367 / 55.82 | element 7 |
| 16 | -3.371 | 0.31 | air | asphere |
| 17 | -2.859 | 0.4 | 1.53367 / 55.82 | element 8, asphere |
| 18 | 7.386 | d18 | air |  |
| 19 | 9.352 | 0.83 | 1.63493 / 23.9 | element 9, asphere |
| 20 | -20.773 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.274 | -1.99537E-03 | -2.58039E-05 | -9.39645E-06 |
| 8 | -2.228 | 4.53625E-03 | -8.1328E-05 | 6.82728E-06 |
| 9 | 4.423 | 1.67943E-03 | -7.88648E-05 | -2.62814E-06 |
| 14 | -4.001 | 1.10666E-03 | 1.80226E-04 | 7.82646E-05 |
| 16 | 0 | 4.61411E-03 | -1.41368E-04 | -1.27075E-04 |
| 17 | 0 | 7.23481E-03 | -3.46512E-04 | -1.21948E-04 |
| 19 | 0 | -1.53947E-03 | -2.068E-05 | 0 |
| 20 | 0 | 5E-04 | -4.88652E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 9.69 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
