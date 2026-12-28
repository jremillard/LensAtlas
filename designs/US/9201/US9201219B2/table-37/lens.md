# Camera lens, 10 elements, 89.78 mm, f/2.87

- lens: US9201219B2/table-37
- source: US9201219B2
- example: Table 37, TABLE-US-00037 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.78
- f_number: 2.87
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and 2 aspheric surfaces. The focal length is 89.78 mm at f/2.87, with a
half field of 21.3 degrees.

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
- Half field: 21.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 801.15 | 2.5 | 1.66755 / 41.9 | element 1 |
| 2 | 43.839 | 17.638 | air |  |
| 3 | 57.889 | 7.49 | 1.8061 / 33.3 | element 2 |
| 4 | 1118.478 | 3.944 | air |  |
| 5 | 82.838 | 7.64 | 1.497 / 81.6 | element 3 |
| 6 | -171.499 | 10.144 | air |  |
| 7 | -197.079 | 2 | 1.56883 / 56 | element 4, asphere |
| 8 | 110.909 | 5.56 | air |  |
| 9 | infinity | 7.484 | air | stop |
| 10 | -33.934 | 1.4 | 1.80518 / 25.5 | element 5 |
| 11 | 447.167 | 8.5 | 1.497 / 81.6 | element 6 |
| 12 | -32.827 | 0.25 | air |  |
| 13 | 74.739 | 5.572 | 1.80101 / 40.9 | element 7 |
| 14 | -133.789 | 5.68 | air | asphere |
| 15 | 210.515 | 1.5 | 1.76182 / 26.6 | element 8 |
| 16 | 61.029 | 4.786 | air |  |
| 17 | 210.371 | 4.99 | 1.80518 / 25.5 | element 9 |
| 18 | -71.924 | 4.434 | air |  |
| 19 | -59.278 | 1.45 | 1.56732 / 42.8 | element 10 |
| 20 | 235.864 | 71.810484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | 2.067E-07 |
| 14 | 0 | 1.399E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.78 | mm | 0.359 | printed | TABLE-US-00037 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 71.81 | mm | 0.287 | printed | TABLE-US-00037 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.3 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
