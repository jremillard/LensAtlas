# Zoom lens, 10 elements, 11.38 to 25.03 mm, f/5.11 to 6.96

- lens: US12809137B2/example-6
- source: US12809137B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.38 to 25.03
- f_number: 5.11 to 6.96
- half_field_deg: 55.5 to 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 7 aspheric surfaces. The focal length is 11.38 to 25.03
mm at f/5.11 to 6.96, with a half field of 55.5 to 27.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 11.38 | 5.11 | 55.5 | 21.67 | 11.65 | 1.29 |
| 2 | 16.09 | 5.86 | 41.1 | 12.01 | 14.69 | 5.31 |
| 3 | 25.03 | 6.96 | 27.7 | 1.9 | 9.57 | 15.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.9515 | 0.9998 | 1.6516 / 58.54 | element 1 |
| 2 | 15.0603 | 4.2253 | air |  |
| 3 | 24.0499 | 0.649 | 1.64 / 60.08 | element 2 |
| 4 | 12.1907 | 0.1 | 1.51876 / 54.04 | element 3 |
| 5 | 12.2218 | 6.1419 | air | asphere |
| 6 | 78.996 | 1.1189 | 1.54436 / 56.03 | element 4, asphere |
| 7 | 16.8044 | 0.748 | air | asphere |
| 8 | 27.0672 | 1.8998 | 1.95906 / 17.47 | element 5 |
| 9 | 43.5278 | d9 | air |  |
| 10 | 9.6945 | 2.256 | 1.66121 / 20.35 | element 6, asphere |
| 11 | 20.9241 | 0.2602 | air | asphere |
| 12 | 57.4672 | 1.4169 | 2.00272 / 19.32 | element 7 |
| 13 | 11.3095 | 0.2376 | air |  |
| 14 | 16.7101 | 1.5083 | 1.72916 / 54.68 | element 8 |
| 15 | -24.3191 | 2.3063 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 125.5293 | 3.2095 | 1.43875 / 94.66 | element 9 |
| 18 | -15.7059 | d18 | air |  |
| 19 | -21.1372 | 3 | 1.54436 / 56.03 | element 10, asphere |
| 20 | -52.2299 | 17.03 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.5349362E-05 | 2.176374E-07 | -1.4083218E-10 | 8.7175931E-13 | 1.7117746E-14 |
| 6 | 0 | -7.956257E-06 | 1.9020094E-07 | -3.2570118E-09 | 3.5023109E-11 | -1.7793642E-13 |
| 7 | 0 | -5.1201558E-05 | -3.8333535E-07 | 1.5249139E-09 | -1.2541753E-11 | -4.2603422E-14 |
| 10 | 0 | 2.0693933E-05 | -2.0028603E-07 | 2.9531644E-08 | 2.1111292E-11 | 0 |
| 11 | 0 | 9.3486498E-05 | 7.2501884E-07 | -4.8399286E-08 | 3.5882195E-09 | 0 |
| 19 | 0 | 3.3136192E-05 | 7.5953225E-07 | -3.5954715E-08 | 5.4638274E-10 | -3.4392209E-12 |
| 20 | 0 | 1.165883E-04 | 1.3146276E-07 | -9.2076502E-09 | 1.2984352E-10 | -7.2127433E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.38 | mm | 0.0455 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.03 | mm | 0.0681 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 16.09 | mm | 0.0644 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.03 | mm | 0.0681 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 25.03 | mm | 0.1 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.03 | mm | 0.0681 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
