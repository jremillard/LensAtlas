# Camera lens, 10 elements, 88.55 mm, f/2.88

- lens: US9201219B2/table-45
- source: US9201219B2
- example: Table 45, TABLE-US-00045 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.55
- f_number: 2.88
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 88.55 mm at f/2.88, with a
half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1351.161 | 2.5 | 1.63854 / 55.5 | element 1 |
| 2 | 47.061 | 21.2 | air |  |
| 3 | 65.007 | 6.65 | 1.8042 / 46.5 | element 2 |
| 4 | 334.047 | 4.21 | air |  |
| 5 | 65.288 | 6.01 | 1.59282 / 68.6 | element 3 |
| 6 | -259.126 | 12.78 | air |  |
| 7 | -319.084 | 2 | 1.618 / 63.4 | element 4 |
| 8 | 99.906 | 5.69 | air |  |
| 9 | infinity | 5.85 | air | stop |
| 10 | -49.185 | 1.4 | 1.8061 / 33.3 | element 5 |
| 11 | 60.987 | 7.99 | 1.497 / 81.6 | element 6 |
| 12 | -40.93 | 0.25 | air |  |
| 13 | 61.777 | 5.18 | 1.80139 / 45.5 | element 7 |
| 14 | -191.077 | 5.68 | air | asphere |
| 15 | -114.378 | 1.5 | 1.54814 / 45.8 | element 8 |
| 16 | 63.756 | 5.08 | air |  |
| 17 | 911.791 | 5.51 | 1.8042 / 46.5 | element 9 |
| 18 | -49.104 | 4.22 | air |  |
| 19 | -45.079 | 1.45 | 1.48749 / 70.4 | element 10 |
| 20 | -267.36 | 71.706311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | 1.013E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.55 | mm | 0.354 | printed | TABLE-US-00045 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 71.71 | mm | 0.287 | printed | TABLE-US-00045 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
