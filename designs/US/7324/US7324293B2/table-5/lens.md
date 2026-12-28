# Camera lens, 9 elements, 21.6 mm, f/3.3

- lens: US7324293B2/table-5
- source: US7324293B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.6
- f_number: 3.3
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 21.6 mm at f/3.3, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.02 | 1.9 | 1.66672 / 48.3 | element 1 |
| 2 | 393.172 | 0.1 | air |  |
| 3 | 18.258 | 0.15 | 1.52972 / 42.7 | element 2, asphere |
| 4 | 16.938 | 1.1 | 1.804 / 46.6 | element 3 |
| 5 | 7.65 | 4.23 | air |  |
| 6 | 25.571 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 10.183 | 1.42 | air |  |
| 8 | 14.055 | 3.28 | 1.80518 / 25.4 | element 5 |
| 9 | 1551.792 | 3.68 | air |  |
| 10 | infinity | 1.25 | air | stop in the patent, stop |
| 11 | -6615.794 | 2.32 | 1.53172 / 48.9 | 10 in the patent, element 6 |
| 12 | -17.53 | 1.5 | 1.80518 / 25.4 | 11 in the patent, element 7 |
| 13 | 43.071 | 0.53 | air | 12 in the patent |
| 14 | -255.095 | 2.97 | 1.497 / 81.6 | 13 in the patent, element 8 |
| 15 | -11.269 | 0.1 | air | 14 in the patent |
| 16 | -91.438 | 2.08 | 1.6968 / 55.5 | 15 in the patent, element 9 |
| 17 | -19.36 | 38.516837 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.1989E-05 | -3.2959E-08 | 1.162E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6 | mm | 0.0864 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.52 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
