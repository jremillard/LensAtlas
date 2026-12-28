# Wide-angle lens, 14 elements, 20.09 mm, f/1.88

- lens: US12326546B2/example-4
- source: US12326546B2
- example: Example 4, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.09
- f_number: 1.88
- half_field_deg: 47.11
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 14 elements and 6 aspheric
surfaces. The focal length is 20.09 mm at f/1.88, with a half field of 47.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.1128 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 272.7766 | 2.276 | 1.95375 / 32.3 | element 1 |
| 2 | 1000 | 0.3 | air |  |
| 3 | 41.7835 | 1.2 | 1.87071 / 40.7 | element 2 |
| 4 | 16.8022 | 5.4796 | air |  |
| 5 | 27.3378 | 1 | 1.59282 / 68.6 | element 3 |
| 6 | 18.7064 | 5.8718 | air |  |
| 7 | 425.5662 | 1 | 1.497 / 81.6 | element 4 |
| 8 | 27.1462 | 3.5 | air |  |
| 9 | 43.0352 | 7 | 2.00069 / 25.5 | element 5 |
| 10 | -672.9666 | 5.0134 | air |  |
| 11 | -25.8414 | 2.7908 | 1.80998 / 40.9 | element 6, asphere |
| 12 | -40.0903 | 2.3013 | air | asphere |
| 13 | infinity | 3.1846 | air | stop |
| 14 | -455.7271 | 5.8703 | 1.59282 / 68.6 | element 7 |
| 15 | -22.0574 | 0.5 | air |  |
| 16 | 27.2269 | 1 | 2.001 / 29.1 | element 8 |
| 17 | 19.941 | 0.01 | 1.56732 / 42.8 | element 9 |
| 18 | 19.941 | 9.764 | 1.497 / 81.6 | element 10 |
| 19 | -32.9859 | 0.5 | air |  |
| 20 | 67.5662 | 1 | 1.90366 / 31.3 | element 11 |
| 21 | 21.1224 | 5.4089 | air |  |
| 22 | 26.5359 | 5.3086 | 1.772 / 50 | element 12, asphere |
| 23 | 60.5037 | 2.0967 | air | asphere |
| 24 | -269.0762 | 2.5 | 1.80998 / 40.9 | element 13, asphere |
| 25 | 1030.7929 | 5.8655 | air | asphere |
| 26 | 134.9112 | 4 | 1.497 / 81.6 | element 14 |
| 27 | 219.1237 | 18.469707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 1 | 1.10368E-04 | -1.04634E-07 | -1.61096E-09 | 5.71498E-12 |
| 12 | -0.679439 | 1.10227E-04 | 1.00898E-09 | -1.8281E-09 | 4.75696E-12 |
| 22 | 0 | 7.12261E-06 | -4.38761E-09 | -7.1265E-11 | 1.28777E-12 |
| 23 | 0 | 9.88357E-06 | -6.79134E-08 | 4.46782E-10 | 8.97688E-13 |
| 24 | 0 | 1.13963E-04 | -2.45687E-07 | 1.09709E-09 | -2.30038E-12 |
| 25 | 0 | 1.23599E-04 | -8.43234E-08 | 6.91081E-10 | -1.83371E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.09 | mm | 0.0804 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.5 | mm | 0.074 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.1128 deg | 19.586 | mm | 0.392 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
