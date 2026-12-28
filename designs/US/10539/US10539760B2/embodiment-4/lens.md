# Wide-angle lens, 6 elements, 4.22 mm, f/1.65

- lens: US10539760B2/embodiment-4
- source: US10539760B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.65
- half_field_deg: 63.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length
is 4.22 mm at f/1.65, with a half field of 63.5 degrees.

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
- Half field: 63.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.088 | 1.2 | 1.804 / 46.5 | element 1 |
| 2 | 4.463 | 3.788 | air |  |
| 3 | -8.102 | 1.293 | 1.657 / 21.2 | element 2, asphere |
| 4 | 25.657 | 0.359 | air | asphere |
| 5 | 12.654 | 4.15 | 2.001 / 25.5 | element 3 |
| 6 | -12.654 | 2.199 | air |  |
| 7 | infinity | 0.253 | air | stop |
| 8 | 7.39 | 2.675 | 1.534 / 55.9 | element 4, asphere |
| 9 | -4.432 | -0.316 | air | asphere |
| 10 | infinity | 0.421 | air |  |
| 11 | 32.043 | 1.064 | 1.657 / 21.2 | element 5, asphere |
| 12 | 2.989 | 0.332 | air | asphere |
| 13 | 8.803 | 1.99 | 1.534 / 55.9 | element 6, asphere |
| 14 | -11.06 | 3.5 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -9.0773 | 4.9861E-04 | -5.8167E-05 | 1.8662E-06 | 0 |
| 4 | -84.569 | 3.8606E-03 | -1.3951E-04 | 3.8038E-06 | 0 |
| 8 | -0.44574 | 1.2485E-03 | 4.347E-05 | 2.1477E-06 | -1.4914E-07 |
| 9 | -10.416 | -1.8006E-03 | 2.6134E-04 | -1.6358E-05 | 2.8597E-08 |
| 11 | -72.663 | -8.7787E-03 | 6.0398E-04 | -3.4403E-05 | 1.6662E-07 |
| 12 | -4.8721 | 9.8449E-04 | -7.734E-05 | -2.1716E-06 | 1.1191E-07 |
| 13 | -21.186 | 9.1496E-03 | -7.4117E-04 | 3.6967E-05 | -6.2998E-07 |
| 14 | 7.4993 | 2.7731E-03 | 5.1329E-05 | 1.7064E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.89 | mm | 0.0551 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.09 | mm | 0.0407 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.51 | mm | 0.0761 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
