# Camera lens, 10 elements, 92.28 mm, f/2.9

- lens: US9001440B2/table-21
- source: US9001440B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 92.28
- f_number: 2.9
- half_field_deg: 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 10
elements and one aspheric surface. The focal length is 92.28 mm at f/2.9, with a half field of 20.4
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
- Half field: 20.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 863.309 | 2.5 | 1.7725 / 49.6 | element 1 |
| 2 | 46.45 | 18.57 | air |  |
| 3 | 56.361 | 9.79 | 1.83481 / 42.7 | element 2 |
| 4 | -308.43 | 14.33 | air |  |
| 5 | 149.477 | 13.07 | 1.59282 / 68.6 | element 3 |
| 6 | -33.606 | 2 | 1.58144 / 40.9 | element 4 |
| 7 | 633.069 | 4 | air |  |
| 8 | infinity | 7.64 | air | stop |
| 9 | -32.938 | 2 | 1.68893 / 31.2 | element 5 |
| 10 | 181.952 | 9.23 | 1.497 / 81.6 | element 6 |
| 11 | -44.594 | 0.2 | air |  |
| 12 | 154.466 | 5.55 | 1.8061 / 40.7 | element 7 |
| 13 | -79.48 | 4.999 | air | asphere |
| 14 | -1374.147 | 2 | 1.48749 / 70.4 | element 8 |
| 15 | 56.337 | 9.48 | air |  |
| 16 | -101.426 | 4.39 | 1.834 / 37.3 | element 9 |
| 17 | -58.472 | 10.25 | air |  |
| 18 | -45.671 | 2 | 1.7725 / 49.6 | element 10 |
| 19 | -60.467 | 60.002544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | 1.135E-06 | 1.385E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 92.28 | mm | 0.369 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60 | mm | 0.24 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.4 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
