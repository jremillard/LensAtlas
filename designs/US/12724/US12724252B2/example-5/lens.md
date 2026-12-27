# Camera lens, 9 elements, 18.4 mm, f/5.71

- lens: US12724252B2/example-5
- source: US12724252B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 5.71
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 9 elements and 6 aspheric surfaces. The
focal length is 18.4 mm at f/5.71, with a half field of 19.7 degrees.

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
- Half field: 19.701 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -281.384 | 1 | 1.72916 / 54.61 | element 1 |
| 2 | 9.554 | 0.05 | 1.56093 / 36.64 | element 2 |
| 3 | 6.796 | 2.869 | air | asphere |
| 4 | 13.179 | 2.3 | 1.90265 / 35.72 | element 3 |
| 5 | 35.513 | 8.428 | air |  |
| 6 | infinity | 1 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.899 | 3.043 | 1.496997 / 81.61 | element 4 |
| 9 | -42.666 | 0.476 | air |  |
| 10 | 15.768 | 1.421 | 1.531131 / 55.75 | element 5, asphere |
| 11 | 16.691 | 0.7 | air | asphere |
| 12 | -25.255 | 2.16 | 1.496997 / 81.61 | element 6 |
| 13 | -6.778 | 0.9 | 1.882023 / 37.22 | element 7 |
| 14 | -20.575 | 7.745 | air | asphere |
| 15 | -10.893 | 1.2 | 1.882023 / 37.22 | element 8, asphere |
| 16 | -15.024 | 4.127 | air | asphere |
| 17 | 111.885 | 2.987 | 1.95375 / 32.33 | element 9 |
| 18 | -182.14 | 8.598791 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.52 | -7.8376E-05 | -1.0021E-06 | 4.2191E-09 | -2.0788E-10 |
| 10 | 0 | -5.5094E-04 | -3.036E-06 | 6.0886E-08 | 3.2465E-08 |
| 11 | 0 | -8.356E-04 | -8.8381E-06 | 1.6661E-07 | 7.8627E-08 |
| 14 | 0 | 5.8322E-04 | 1.2048E-05 | 2.4869E-07 | -1.0244E-08 |
| 15 | 0 | 3.4821E-04 | -2.5826E-06 | 1.3777E-08 | -1.0716E-10 |
| 16 | 0 | 3.0694E-04 | -2.1817E-06 | 4.7344E-09 | -5.5702E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.603 | mm | 0.0344 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.701 deg | 19.701 | mm | 0.394 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.54336). The patent means something else, or the number was misread.
