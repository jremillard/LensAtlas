# Camera lens, 8 elements, 8.5 mm, f/1.9

- lens: US8970968B2/table-25
- source: US8970968B2
- example: Table 25, TABLE-US-00025 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.5
- f_number: 1.9
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Ricoh Imaging Company, Ltd. from the patent "Photographing lens system". It
has 8 elements and 3 aspheric surfaces. The focal length is 8.5 mm at f/1.9, with a half field of
30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.928 | 0.8 | 1.6968 / 55.5 | element 1 |
| 2 | 6.395 | 3.089 | air |  |
| 3 | -18.134 | 0.8 | 1.59551 / 39.2 | element 2 |
| 4 | 10.028 | 5 | 1.883 / 40.8 | element 3 |
| 5 | -24.786 | 0.1 | air |  |
| 6 | 8.659 | 3.378 | 1.7725 / 49.6 | element 4 |
| 7 | -14.254 | 0.8 | 1.59551 / 39.2 | element 5 |
| 8 | 130.121 | 1.24 | air |  |
| 9 | infinity | 1.808 | air | stop |
| 10 | -8.493 | 0.8 | 1.76182 / 26.6 | element 6 |
| 11 | 5.628 | 3.439 | 1.75501 / 51.2 | element 7 |
| 12 | -40.577 | 1.297 | air | asphere |
| 13 | 14.756 | 2.17 | 1.8061 / 40.7 | element 8, asphere |
| 14 | -23.985 | 5.088 | air | asphere |
| 15 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.530705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 3.135E-04 | 2.607E-05 | -2.321E-07 |
| 13 | 0 | -3.426E-04 | 6.564E-06 | 6.307E-08 |
| 14 | 0 | -1.363E-04 | -4.885E-06 | 2.545E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.5 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.5 deg | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
