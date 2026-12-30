# Camera lens, 13 elements, 14.42 mm, f/3.61

- lens: US8537249B2/embodiment-7
- source: US8537249B2
- example: Embodiment 7, TABLE-US-00025 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.42
- f_number: 3.61
- half_field_deg: 39.96
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements and 5 aspheric surfaces. The focal length is 14.42
mm at f/3.61, with a half field of 39.96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9647 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.9608 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 20.4321 | 5.6882 | 1.772 / 50 | element 2 |
| 3 | 409.9525 | 1.0644 | air | asphere |
| 4 | 401.629 | 0.85 | 1.91082 / 35.2 | element 3 |
| 5 | 9.7821 | 3.9654 | air |  |
| 6 | -24.9005 | 1 | 1.694 / 56.3 | element 4, asphere |
| 7 | 31.5645 | 0.15 | air |  |
| 8 | 20.338 | 1.9991 | 1.94595 / 18 | element 5 |
| 9 | 130.772 | 14.9577 | air |  |
| 10 | 10.4356 | 2.1189 | 1.70154 / 41.1 | element 6 |
| 11 | 19.5283 | 0.15 | air |  |
| 12 | 9.9763 | 0.5 | 1.90366 / 31.3 | element 7 |
| 13 | 6.4991 | 2.3793 | 1.512 / 52.1 | element 8 |
| 14 | 12.9735 | 2.2636 | air | asphere |
| 15 | infinity | 3.5 | air | stop |
| 16 | 17.0523 | 3.1893 | 1.5425 / 62.9 | element 9, asphere |
| 17 | -10.1879 | 0.5 | 1.78472 / 25.7 | element 10 |
| 18 | -16.0374 | 3.1 | air |  |
| 19 | 18.5254 | 0.6 | 1.8061 / 33.3 | element 11 |
| 20 | 10.9853 | 4.3231 | air |  |
| 21 | -17.0297 | 0.6 | 1.8061 / 33.3 | element 12 |
| 22 | -32.9561 | 2.2873 | air |  |
| 23 | 131.4028 | 3.8636 | 1.81 / 41 | element 13 |
| 24 | -34.0204 | 14.949 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.44108E-06 | 0 |
| 6 | 0 | 1.44389E-05 | 1.22266E-07 |
| 14 | 0 | 1.70402E-04 | 1.61644E-06 |
| 16 | 0 | -8.3786E-05 | 3.14354E-07 |
| 24 | 0 | 3.17288E-06 | -1.72491E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4199 | mm | 0.0577 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.95 | mm | 0.0598 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.9647 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: thicknesses.
- **Corrected:** the calculated image distance was 14.729081 here. The narrow beam on the axis meets at 14.949;
  two separate calculations agree on this.
