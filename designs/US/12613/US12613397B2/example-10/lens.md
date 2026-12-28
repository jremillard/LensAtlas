# Camera lens, 13 elements, 56.66 mm, f/1.75

- lens: US12613397B2/example-10
- source: US12613397B2
- example: Example 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.66
- f_number: 1.75
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 56.66 mm at f/1.75, with a half field of
25.8 degrees.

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
- Half field: 25.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.4967 | 1.5004 | 1.51601 / 64.38 | element 1 |
| 2 | 43.7347 | 4.0249 | air |  |
| 3 | 51.156 | 7.3936 | 1.58313 / 59.46 | element 2, asphere |
| 4 | -101.472 | 8.08 | air | asphere |
| 5 | 50.3122 | 6.5974 | 1.59349 / 67.33 | element 3 |
| 6 | -89.357 | 1.5105 | 1.58 / 40 | element 4 |
| 7 | 370.2398 | 4.5705 | air |  |
| 8 | infinity | 5.8219 | air | stop |
| 9 | -57.5888 | 1.5101 | 1.81766 / 24.12 | element 5 |
| 10 | 32.5428 | 5.4346 | 1.99999 / 19.97 | element 6 |
| 11 | 494.0704 | 5.9097 | air |  |
| 12 | -31.747 | 1.0002 | 1.58534 / 39.47 | element 7 |
| 13 | 200.2081 | 0.3012 | air |  |
| 14 | 237.0926 | 6.9125 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -36.7779 | 1.5001 | air | asphere |
| 16 | 65.2398 | 1.2503 | 1.738 / 32.33 | element 9 |
| 17 | 39.75 | 14.4583 | 1.497 / 81.54 | element 10 |
| 18 | -35.8321 | 1.5 | air |  |
| 19 | 57.3259 | 7.9703 | 1.99999 / 23.16 | element 11 |
| 20 | -124.2765 | 1.5201 | 1.74052 / 27.97 | element 12 |
| 21 | 30.4689 | 13.3417 | air |  |
| 22 | -58.1711 | 1.0004 | 1.94595 / 17.98 | element 13 |
| 23 | -120.6664 | 18.0497 | air |  |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.1088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.8305746E-07 | 1.0516822E-10 | 2.0790626E-12 | 4.1583041E-16 | -3.6052648E-17 | 2.6729597E-20 | 6.8111301E-23 |
| 4 | 0 | -5.927819E-07 | -2.0245855E-10 | 3.9735051E-12 | -8.2659522E-15 | -2.9365973E-17 | 7.2956233E-20 | -4.0957051E-23 |
| 14 | 0 | -6.6890946E-06 | 6.8330568E-09 | 5.6627438E-11 | -2.1539694E-13 | 9.2126224E-16 | -2.4432692E-19 | -3.5146956E-21 |
| 15 | 0 | 2.9449477E-06 | 2.0859421E-09 | 4.7946998E-11 | -7.1653446E-14 | 9.4448778E-17 | 1.7848308E-18 | -4.0489303E-21 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 6.0317281E-25 | -1.7004826E-27 |
| 4 | 6.8351219E-25 | -1.7608335E-27 |
| 14 | 6.500392E-24 | -2.7289068E-27 |
| 15 | 2.3788955E-24 | 4.4713888E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.66 | mm | 0.227 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.27 | mm | 0.0851 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
