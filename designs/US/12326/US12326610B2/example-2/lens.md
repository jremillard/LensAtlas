# Camera lens, 10 elements, 48.891 mm, f/1.83

- lens: US12326610B2/example-2
- source: US12326610B2
- example: Example 2, TABLE-US-00008 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.891
- f_number: 1.83
- half_field_deg: 23.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 10 elements and 6 aspheric
surfaces. The focal length is 48.891 mm at f/1.83, with a half field of 23.83 degrees.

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
- Half field: 23.8296 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.5607 | 2.5436 | 1.999 / 18 | element 1 |
| 2 | 73.6689 | 0.3 | air |  |
| 3 | 29.9744 | 1.2 | 1.497 / 81.6 | element 2 |
| 4 | 20.7562 | 8.6505 | air |  |
| 5 | -26.234 | 1.2 | 1.65166 / 30.6 | element 3 |
| 6 | 35.1901 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 35.1901 | 5.3579 | 1.64068 / 60.6 | element 5 |
| 8 | -285.3508 | 0.738 | air |  |
| 9 | infinity | 2.87 | air | stop |
| 10 | 69.0593 | 9.8066 | 1.59788 / 64.7 | element 6 |
| 11 | -44.5761 | 0.9999 | air |  |
| 12 | 43.1625 | 7.6413 | 1.5157 / 55.8 | element 7, asphere |
| 13 | -65.8124 | 1.8 | air | asphere |
| 14 | 24.1333 | 2.1848 | 1.51607 / 56.3 | element 8, asphere |
| 15 | 15.757 | 16.3945 | air | asphere |
| 16 | 532.3777 | 7.4026 | 1.5157 / 55.8 | element 9, asphere |
| 17 | -34.6413 | 13.5717 | air | asphere |
| 18 | -23.017 | 1.8865 | 1.85057 / 20.8 | element 10 |
| 19 | -52.4368 | 13.3419 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.55697E-06 | 8.96331E-09 | 1.85826E-13 | 4.31685E-15 |
| 13 | 0 | 9.78416E-06 | 6.08302E-09 | 0 | 0 |
| 14 | 0 | -3.15483E-05 | -2.40821E-09 | -7.4127E-12 | 0 |
| 15 | -1.42129 | 4.29968E-06 | -1.56481E-08 | 2.83556E-11 | 0 |
| 16 | 0 | 2.68728E-05 | -7.77296E-09 | 9.37812E-12 | 0 |
| 17 | 0 | 1.45815E-05 | -9.8364E-09 | 2.93509E-11 | -2.74094E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.8914 | mm | 0.196 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.8296 deg | 20.7445 | mm | 0.415 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
