# Camera lens, 14 elements, 1 mm, f/1.7

- lens: US9195034B2/example-2
- source: US9195034B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.7
- half_field_deg: 42.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Lens for projection and projection-type
display apparatus". It has 14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.7,
with a half field of 42.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.5313 | 0.5422 | 1.491 / 57.58 | element 1, asphere |
| 2 | -32.4926 | 0.5862 | air | asphere |
| 3 | 5.6888 | 0.1782 | 1.618 / 63.33 | element 2 |
| 4 | 1.6301 | 1.2614 | air |  |
| 5 | -3.2295 | 0.1492 | 1.7725 / 49.6 | element 3 |
| 6 | 4.8073 | 0.7384 | air |  |
| 7 | 9.0892 | 0.1367 | 1.7552 / 27.51 | element 4 |
| 8 | 2.8497 | 1.3279 | 1.70154 / 41.24 | element 5 |
| 9 | -4.6773 | 1.9525 | air |  |
| 10 | 4.6246 | 0.7603 | 1.62041 / 60.29 | element 6 |
| 11 | -9.2442 | 1.0917 | air |  |
| 12 | infinity | 1.573 | air | stop |
| 13 | -2.1123 | 0.0929 | 1.7725 / 49.6 | element 7 |
| 14 | 5.21 | 0.1295 | air |  |
| 15 | 2.9854 | 0.5059 | 1.56732 / 42.82 | element 8 |
| 16 | -2.8702 | 0.4191 | air |  |
| 17 | 8.8617 | 0.6972 | 1.48749 / 70.23 | element 9 |
| 18 | -1.7401 | 0.0115 | air |  |
| 19 | -1.703 | 0.1403 | 1.7725 / 49.6 | element 10 |
| 20 | 2.7769 | 0.6552 | 1.497 / 81.54 | element 11 |
| 21 | -3.0533 | 0.031 | air |  |
| 22 | 7.0838 | 0.6949 | 1.497 / 81.54 | element 12 |
| 23 | -2.5543 | 0.1398 | 1.84666 / 23.78 | element 13 |
| 24 | -4.071 | 0.031 | air |  |
| 25 | 3.8327 | 0.5062 | 1.58913 / 61.14 | element 14 |
| 26 | -15.2348 | 1.1958 | air |  |
| 27 | infinity | 2.2462 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.000158 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.9597E-02 | 3.74571E-02 | -1.52517E-02 | 1.11721E-03 | 4.54244E-04 | -3.1417E-05 | -1.27554E-05 |
| 2 | -3.79783 | 3.55774E-02 | 1.91154E-02 | -2.95106E-03 | -1.493E-03 | -2.33958E-04 | 2.50818E-05 | 2.46706E-05 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -1.02943E-07 | 1.82316E-07 | 1.39372E-08 |
| 2 | 4.20262E-06 | 8.03585E-07 | -5.63873E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.677 | mm | 0.0107 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.35 deg | 0.906 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
