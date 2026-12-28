# Camera lens, 11 elements, 88.8 mm, f/2.88

- lens: US9201219B2/table-21
- source: US9201219B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.8
- f_number: 2.88
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 11 elements and one aspheric surface. The focal length is 88.8 mm at f/2.88, with a
half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 658.496 | 2 | 1.72916 / 54.7 | element 1 |
| 2 | 43.844 | 18.04 | air |  |
| 3 | 57.724 | 7.37 | 1.8042 / 46.5 | element 2 |
| 4 | -8802.094 | 2.99 | air |  |
| 5 | 91.086 | 5.95 | 1.497 / 81.6 | element 3 |
| 6 | -182.284 | 9.25 | air |  |
| 7 | -269.188 | 1.45 | 1.64769 / 33.8 | element 4 |
| 8 | 34.65 | 4.56 | 1.84666 / 23.8 | element 5 |
| 9 | 72.895 | 6.2 | air |  |
| 10 | infinity | 6.1 | air | stop |
| 11 | -48.574 | 1.4 | 1.71736 / 29.5 | element 6 |
| 12 | 43.801 | 8.04 | 1.497 / 81.6 | element 7 |
| 13 | -66.443 | 0.25 | air |  |
| 14 | 69.46 | 6.34 | 1.80139 / 45.5 | element 8 |
| 15 | -83.906 | 5.68 | air | asphere |
| 16 | infinity | 1.5 | 1.56883 / 56 | element 9 |
| 17 | 54.405 | 4.87 | air |  |
| 18 | 169.367 | 4.26 | 1.8061 / 33.3 | element 10 |
| 19 | -119.653 | 2.98 | air |  |
| 20 | -506.702 | 1.45 | 1.6398 / 34.6 | element 11 |
| 21 | 156.398 | 78.011858 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | 0 | 1.67E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.8 | mm | 0.355 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 78.02 | mm | 0.312 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
