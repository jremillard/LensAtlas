# Camera lens, 13 elements, 48.249 mm, f/1.86

- lens: US12326610B2/example-4
- source: US12326610B2
- example: Example 4, TABLE-US-00022 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.249
- f_number: 1.86
- half_field_deg: 24.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 13 elements and 5 aspheric
surfaces. The focal length is 48.249 mm at f/1.86, with a half field of 24.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.3907 | 5.604 | 1.89146 / 25.9 | element 1 |
| 2 | 61.193 | 0.3 | air |  |
| 3 | 48.4821 | 1.2 | 1.56786 / 43.5 | element 2 |
| 4 | 17.0494 | 12.6099 | air |  |
| 5 | -24.3442 | 1.2225 | 1.66002 / 29.8 | element 3 |
| 6 | 24.602 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 24.602 | 7.53 | 1.63367 / 61.2 | element 5 |
| 8 | -61.7999 | 0.738 | air |  |
| 9 | infinity | 2.87 | air | stop |
| 10 | 56.1321 | 6.8402 | 1.59282 / 68.6 | element 6 |
| 11 | -56.4395 | 0.3 | air |  |
| 12 | 94.09 | 6.0711 | 1.5157 / 55.8 | element 7, asphere |
| 13 | -41.1566 | 1.8 | air | asphere |
| 14 | -90.8229 | 2.806 | 1.5157 / 55.8 | element 8 |
| 15 | -42.7675 | 0.3 | air | asphere |
| 16 | 223.6523 | 2.545 | 1.999 / 18 | element 9 |
| 17 | -597.3776 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -597.3776 | 1.2 | 1.64193 / 48.1 | element 11 |
| 19 | 26.6351 | 11.2386 | air |  |
| 20 | 395.2095 | 6.5211 | 1.5157 / 55.8 | element 12, asphere |
| 21 | -34.0953 | 12.0712 | air | asphere |
| 22 | -23.1636 | 1.2 | 1.74373 / 24.5 | element 13 |
| 23 | -52.8198 | 12.9123 | air |  |
| 24 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -3.39428E-06 | -8.85129E-11 | -2.5331E-11 | 2.40292E-14 |
| 13 | 0 | 1.09393E-05 | -1.3033E-08 | 0 | 0 |
| 15 | -1.42129 | 1.18141E-05 | -2.64056E-08 | 3.18637E-11 | 0 |
| 20 | 0 | 3.85717E-05 | -4.0725E-08 | 2.6022E-11 | 0 |
| 21 | 0 | 1.85614E-05 | -1.72363E-08 | 4.11325E-12 | -3.11109E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.249 | mm | 0.193 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.1355 deg | 20.5383 | mm | 0.411 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
