# Camera lens, 8 elements, 8.5 mm, f/1.9

- lens: US8970968B2/table-19
- source: US8970968B2
- example: Table 19, TABLE-US-00019 in text.md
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
| 1 | 104.823 | 0.8 | 1.6516 / 58.4 | element 1 |
| 2 | 6.09 | 3.259 | air |  |
| 3 | -17.678 | 0.8 | 1.59551 / 39.2 | element 2 |
| 4 | 8.839 | 2.591 | 1.883 / 40.8 | element 3 |
| 5 | -23.146 | 0.1 | air |  |
| 6 | 9.315 | 2.577 | 1.8042 / 46.5 | element 4 |
| 7 | -14.474 | 0.8 | 1.62004 / 36.3 | element 5 |
| 8 | 95.055 | 1.552 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | -8.124 | 0.8 | 1.76182 / 26.6 | element 6 |
| 11 | 6.147 | 3.097 | 1.6516 / 58.4 | element 7 |
| 12 | -14.373 | 1.271 | air | asphere |
| 13 | 17.877 | 2.017 | 1.883 / 40.8 | element 8, asphere |
| 14 | -23.315 | 5.837 | air | asphere |
| 15 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.529305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 2.232E-04 | 1.714E-05 | 2.565E-08 |
| 13 | 0 | -2.522E-04 | 2.475E-06 | 6.534E-08 |
| 14 | 0 | -1.42E-04 | -3.601E-06 | 1.56E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.5 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.6 deg | 4.65 | mm | 0.093 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
