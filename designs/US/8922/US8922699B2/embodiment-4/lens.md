# Zoom lens, 16 elements, 18.55 to 101.75 mm, f/3.58 to 4.1

- lens: US8922699B2/embodiment-4
- source: US8922699B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 101.75
- f_number: 3.58 to 4.1
- half_field_deg: 38.04 to 7.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 16
elements and 4 aspheric surfaces. The focal length is 18.55 to 101.75 mm at f/3.58 to 4.1, with a
half field of 38.04 to 7.11 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 3.58 | 38.04 | 1.2 | 32.338 | 1.005 | 15.773 |
| 2 | 43.48 | 3.9 | 16.38 | 18.322 | 15.215 | 5.226 | 11.552 |
| 3 | 101.75 | 4.1 | 7.11 | 30.738 | 2.8 | 8.768 | 8.009 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.092 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 52.6581 | 9.935 | 1.59282 / 68.6 | element 2 |
| 3 | -1003.1742 | 0.3 | air |  |
| 4 | 46.4567 | 5.793 | 1.72916 / 54.7 | element 3 |
| 5 | 142.2925 | d5 | air |  |
| 6 | 162.6299 | 1.1 | 2.001 / 29.1 | element 4 |
| 7 | 15.2134 | 5.717 | air |  |
| 8 | -38.8318 | 0.8 | 1.881 / 40.1 | element 5 |
| 9 | 63.4078 | 0.5 | air |  |
| 10 | 31.7217 | 4.033 | 1.92286 / 20.9 | element 6 |
| 11 | -36.254 | 0.5 | air |  |
| 12 | -27.3546 | 0.8 | 1.7725 / 49.6 | element 7 |
| 13 | 200.5999 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 18.9809 | 3.373 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -113.199 | 2 | air | asphere |
| 17 | 47.1293 | 3.251 | 1.59201 / 67 | element 9, asphere |
| 18 | -30.0321 | 0.8 | 1.72825 / 28.3 | element 10 |
| 19 | -66.9897 | 0.5 | air |  |
| 20 | 34.1161 | 0.8 | 1.91082 / 35.3 | element 11 |
| 21 | 12.3129 | 4.262 | 1.48749 / 70.5 | element 12 |
| 22 | -30.0706 | d22 | air |  |
| 23 | 154.0318 | 2.688 | 1.84666 / 23.8 | element 13 |
| 24 | -20.1766 | 0.8 | 1.85135 / 40.1 | element 14 |
| 25 | 16.6588 | d25 | air | asphere |
| 26 | 198.0106 | 4.858 | 1.497 / 81.6 | element 15 |
| 27 | -20.1735 | 0.8 | air |  |
| 28 | -16.8842 | 1.1 | 1.92286 / 20.9 | element 16 |
| 29 | -24.6555 | 13.276 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.26807E-05 | 1.46574E-09 | -1.1182E-10 | -2.44079E-13 |
| 16 | 0 | 3.18362E-05 | -3.28129E-08 | 0 | 0 |
| 17 | 0 | -5.54291E-06 | -4.94157E-08 | 1.24417E-10 | 1.53306E-12 |
| 25 | 0 | 8.49625E-07 | -3.3344E-07 | 5.4319E-09 | -4.75194E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 43.48 | mm | 0.174 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 101.75 | mm | 0.407 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
