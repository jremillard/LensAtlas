# Zoom lens, 12 elements, 18.54 to 145.5 mm, f/3.6 to 5.81

- lens: US8922907B2/example-1
- source: US8922907B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 145.5
- f_number: 3.6 to 5.81
- half_field_deg: 38.88 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and imaging
apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 18.54 to 145.5 mm at
f/3.6 to 5.81, with a half field of 38.88 to 5.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.595 | 38.877 | 1.708 | 19.609 | 18.257 | 39.769978 |
| 2 | 33.356 | 4.366 | 22.816 | 13.133 | 11.878 | 9.088 | 52.520307 |
| 3 | 145.5 | 5.814 | 5.503 | 41.052 | 0.8 | 1.1 | 82.65251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.9387 | 1.3 | 1.84666 / 23.83 | element 1 |
| 2 | 64.3709 | 5.2 | 1.618 / 63.4 | element 2 |
| 3 | -267.6669 | 0.1 | air |  |
| 4 | 41.725 | 2.5 | 1.755 / 52.3 | element 3 |
| 5 | 75.741 | d5 | air |  |
| 6 | 54.5588 | 1.15 | 1.816 / 46.62 | element 4, asphere |
| 7 | 12.5732 | 5.35 | air |  |
| 8 | -35.671 | 0.75 | 1.883 / 40.77 | element 5 |
| 9 | 42.4133 | 0.1 | air |  |
| 10 | 25.9546 | 3.45 | 1.8081 / 22.76 | element 6 |
| 11 | -30.0727 | 1.46 | air |  |
| 12 | -17.1481 | 0.75 | 1.816 / 46.62 | element 7 |
| 13 | -57.6169 | d13 | air |  |
| 14 | infinity | 1.6 | air | stop |
| 15 | 35.9163 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 25.8859 | 0.35 | air |  |
| 17 | 30.2906 | 2.55 | 1.59282 / 68.62 | element 9 |
| 18 | -78.4084 | d18 | air |  |
| 19 | 23 | 4.02 | 1.55332 / 71.69 | element 10 |
| 20 | -778.8285 | 5.99 | air |  |
| 21 | 173.7078 | 3 | 1.883 / 40.77 | element 11, asphere |
| 22 | 20.8382 | 0.5 | air |  |
| 23 | 23.3724 | 9.64 | 1.497 / 81.54 | element 12 |
| 24 | -31.1559 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.724 | 8.53392E-06 | 2.05878E-08 | -2.0013E-10 | 1.33114E-12 |
| 21 | 1 | -1.38229E-05 | 1.5445E-08 | -1.80353E-10 | 8.58685E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.757 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 33.356 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.482 | mm | 0.21 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 145.5 | mm | 0.582 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.477 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
