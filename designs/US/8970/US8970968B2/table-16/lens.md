# Camera lens, 8 elements, 8.5 mm, f/1.9

- lens: US8970968B2/table-16
- source: US8970968B2
- example: Table 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.5
- f_number: 1.9
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Ricoh Imaging Company, Ltd. from the patent "Photographing lens system". It
has 8 elements and 3 aspheric surfaces. The focal length is 8.5 mm at f/1.9, with a half field of
30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -169.547 | 0.8 | 1.8042 / 46.5 | element 1 |
| 2 | 7.023 | 1.884 | air |  |
| 3 | -24.406 | 0.8 | 1.59551 / 39.2 | element 2 |
| 4 | 7.793 | 3.543 | 1.883 / 40.8 | element 3 |
| 5 | -15.079 | 0.1 | air |  |
| 6 | 8.925 | 2.521 | 1.7725 / 49.6 | element 4 |
| 7 | -59.476 | 0.8 | 1.58144 / 40.9 | element 5 |
| 8 | 11.999 | 2.286 | air |  |
| 9 | infinity | 2.391 | air | stop |
| 10 | -6.591 | 1 | 1.76182 / 26.6 | element 6 |
| 11 | 13.278 | 2.334 | 1.6968 / 55.5 | element 7 |
| 12 | -8.902 | 1.23 | air | asphere |
| 13 | 15.516 | 2.318 | 1.72903 / 54 | element 8, asphere |
| 14 | -17.241 | 6.515 | air | asphere |
| 15 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.530381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 4.509E-05 | 1.269E-05 | -3.638E-08 |
| 13 | 0 | -3.303E-04 | 1.786E-06 | 5.489E-08 |
| 14 | 0 | -1.389E-04 | -4.295E-06 | 1.551E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.5 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.6 deg | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
