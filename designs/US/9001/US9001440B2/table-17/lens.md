# Camera lens, 10 elements, 36.12 mm, f/2.9

- lens: US9001440B2/table-17
- source: US9001440B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.12
- f_number: 2.9
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 10
elements and one aspheric surface. The focal length is 36.12 mm at f/2.9, with a half field of 22.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.572 | 1.5 | 1.76932 / 48.7 | element 1 |
| 2 | 20.334 | 16.806 | air |  |
| 3 | 32.19 | 5.67 | 1.835 / 37.3 | element 2 |
| 4 | -72.697 | 1.162 | air |  |
| 5 | 267.166 | 6.741 | 1.58031 / 54.8 | element 3 |
| 6 | -16.057 | 1.2 | 1.58144 / 40.9 | element 4 |
| 7 | 126.981 | 7 | air |  |
| 8 | infinity | 2.636 | air | stop |
| 9 | -18.604 | 1.2 | 1.68893 / 31.2 | element 5 |
| 10 | 33.506 | 4.471 | 1.497 / 81.6 | element 6 |
| 11 | -27.091 | 0.2 | air |  |
| 12 | 100.342 | 3.329 | 1.7 / 56.5 | element 7 |
| 13 | -34.961 | 3 | air | asphere |
| 14 | 119.502 | 1.2 | 1.49745 / 69.1 | element 8 |
| 15 | 42.359 | 6.393 | air |  |
| 16 | -224.093 | 2.787 | 1.834 / 37.3 | element 9 |
| 17 | -47.744 | 0.759 | air |  |
| 18 | -33.324 | 1.2 | 1.7725 / 49.6 | element 10 |
| 19 | -45.404 | 36.000879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | 6.927E-06 | 5.551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.12 | mm | 0.144 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36 | mm | 0.144 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.1 deg | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
