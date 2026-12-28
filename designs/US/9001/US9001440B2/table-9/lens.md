# Camera lens, 10 elements, 60.25 mm, f/2.9

- lens: US9001440B2/table-9
- source: US9001440B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.25
- f_number: 2.9
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 10
elements and one aspheric surface. The focal length is 60.25 mm at f/2.9, with a half field of 19.5
degrees.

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
- Half field: 19.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 229.172 | 1.5 | 1.8042 / 46.5 | element 1 |
| 2 | 28.742 | 3.74 | air |  |
| 3 | 27.868 | 5.93 | 1.8042 / 46.5 | element 2 |
| 4 | -126.789 | 0.2 | air |  |
| 5 | 30.891 | 3.9 | 1.72916 / 54.7 | element 3 |
| 6 | 68.656 | 1.13 | air |  |
| 7 | -303.885 | 1.2 | 1.54072 / 47.2 | element 4 |
| 8 | 32.914 | 5.89 | air |  |
| 9 | infinity | 3 | air | stop |
| 10 | -24.477 | 1.2 | 1.6727 / 32.2 | element 5 |
| 11 | 31.658 | 4.39 | 1.497 / 81.6 | element 6 |
| 12 | -49.563 | 0.68 | air |  |
| 13 | 60.873 | 3.33 | 1.8042 / 46.5 | element 7 |
| 14 | -38.41 | 3 | air | asphere |
| 15 | 154.72 | 1.2 | 1.59282 / 68.6 | element 8 |
| 16 | 36.933 | 4.98 | air |  |
| 17 | -125.739 | 3.73 | 1.7995 / 42.3 | element 9 |
| 18 | -37.452 | 2.65 | air |  |
| 19 | -30.59 | 1.2 | 1.51742 / 52.2 | element 10 |
| 20 | -95.184 | 37.173107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 8.142E-06 | 7.676E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.25 | mm | 0.241 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.17 | mm | 0.149 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
