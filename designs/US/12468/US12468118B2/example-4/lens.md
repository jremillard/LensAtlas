# Wide-angle lens, 12 elements, 9.315 mm, f/1.77

- lens: US12468118B2/example-4
- source: US12468118B2
- example: Example 4, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.315
- f_number: 1.77
- half_field_deg: 49.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 12 elements and 4 aspheric
surfaces. The focal length is 9.315 mm at f/1.77, with a half field of 49.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.938 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.1623 | 1.5 | 1.87071 / 40.7 | element 1 |
| 2 | 10.688 | 2.8392 | air |  |
| 3 | 21.7452 | 2.3 | 1.51602 / 56.5 | element 2, asphere |
| 4 | 11.3452 | 5.5288 | air | asphere |
| 5 | 146.907 | 1 | 1.497 / 81.6 | element 3 |
| 6 | 12.0468 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 12.0468 | 4 | 1.84666 / 23.8 | element 5 |
| 8 | 14.3627 | 6.8102 | air |  |
| 9 | 39.1825 | 2.6924 | 1.90366 / 31.3 | element 6 |
| 10 | -39.1825 | 4.8668 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 33.3168 | 0.8 | 2.001 / 29.1 | element 7 |
| 13 | 10.6436 | 0.01 | 1.56732 / 42.8 | element 8 |
| 14 | 10.6436 | 4.4355 | 1.55032 / 75.5 | element 9 |
| 15 | -37.8343 | 2.5703 | air |  |
| 16 | 21.1788 | 4.3302 | 1.61881 / 63.9 | element 10, asphere |
| 17 | -18.5674 | 1.2015 | air | asphere |
| 18 | 34.0623 | 0.8 | 1.91082 / 35.2 | element 11 |
| 19 | 12.8571 | 5.1519 | air |  |
| 20 | 168.509 | 2.4531 | 1.59283 / 68.6 | element 12 |
| 21 | -28.2574 | 10.8 | air |  |
| 22 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.3448E-04 | -2.40675E-06 | 1.77608E-08 | -7.00153E-11 | 0 | 0 |
| 4 | 0 | 3.78767E-04 | -3.23045E-06 | 2.23521E-08 | -3.15635E-10 | 0 | 0 |
| 16 | 0 | -3.85694E-05 | 3.29081E-07 | -8.57234E-09 | 5.88995E-11 | 1.09634E-13 | 1.8939E-21 |
| 17 | 0 | 3.48156E-05 | -9.85426E-08 | -5.80609E-09 | 3.59244E-11 | 2.12753E-13 | -1.80773E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.3145 | mm | 0.0373 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.938 deg | 10 | mm | 0.2 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
