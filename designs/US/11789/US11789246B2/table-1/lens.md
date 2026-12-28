# Zoom lens, 11 elements, 9.38 to 24.48 mm, f/1.86 to 2.9

- lens: US11789246B2/table-1
- source: US11789246B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.38 to 24.48
- f_number: 1.86 to 2.9
- half_field_deg: 50.38 to 23.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 9.38
to 24.48 mm at f/1.86 to 2.9, with a half field of 50.38 to 23.65 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.38 | 1.86 | 50.38 | 33.914 | 5.468 | 2.72 | 7.218 | 5.249 | 1.142386 |
| 2 | 15.16 | 2.33 | 36.87 | 17.462 | 0.952 | 6.227 | 10.816 | 5.311 | 1.143082 |
| 3 | 24.48 | 2.9 | 23.65 | 4.411 | 0.952 | 12.032 | 15.831 | 4.783 | 1.142766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.674 | 1.904 | 1.6935 / 53.2 | element 1 |
| 2 | 13.289 | 12.865 | air | asphere |
| 3 | -47.357 | 1.36 | 1.5135 / 63.6 | element 2 |
| 4 | 53.421 | 0.324 | air | asphere |
| 5 | 33.783 | 3.264 | 2.0007 / 25.5 | element 3 |
| 6 | 104.441 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 19.091 | 4.352 | 1.7433 / 49.3 | element 4, asphere |
| 9 | -91.087 | 1.708 | air | asphere |
| 10 | 26.607 | 2.856 | 1.5932 / 67.9 | element 5 |
| 11 | -194.792 | 0.952 | 1.738 / 32.3 | element 6 |
| 12 | 12.643 | 4.77 | air |  |
| 13 | 28.917 | 0.952 | 1.7283 / 28.4 | element 7 |
| 14 | 18.811 | 4.488 | 1.4971 / 81.5 | element 8 |
| 15 | -21.776 | d15 | air | asphere |
| 16 | 123.288 | 1.088 | 1.6935 / 53.2 | element 9 |
| 17 | 25.904 | d17 | air | asphere |
| 18 | 43.481 | 4.76 | 1.804 / 46.6 | element 10 |
| 19 | -68.266 | 1.088 | 1.7283 / 28.4 | element 11 |
| 20 | -101.267 | d20 | air |  |
| 21 | infinity | 0.9 | 1.5168 / 63.9 |  |
| 22 | infinity | 1.5 | air |  |
| 23 | infinity | 1 | 1.5168 / 63.9 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.92 | 1.335E-05 | 8.097E-09 | 5.896E-11 | 2.535E-14 |
| 4 | 0 | 1.121E-05 | 1.506E-08 | -5.526E-11 | 1.418E-13 |
| 8 | -2.684 | 3.167E-05 | -4.932E-08 | 0 | 0 |
| 9 | 0 | 1.468E-05 | -1.809E-08 | 0 | 0 |
| 15 | 0 | -9.348E-06 | -3.608E-08 | -7.025E-10 | -7.408E-12 |
| 17 | 0 | 2.161E-05 | 5.468E-08 | -1.462E-09 | 1.043E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.38 | mm | 0.0375 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.14 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.16 | mm | 0.0606 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.14 | mm | 0.00758 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.48 | mm | 0.0979 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.14 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
