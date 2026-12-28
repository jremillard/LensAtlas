# Camera lens, 10 elements, 90.2 mm, f/2.85

- lens: US9201219B2/table-33
- source: US9201219B2
- example: Table 33, TABLE-US-00033 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.2
- f_number: 2.85
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.2 mm at f/2.85, with a
half field of 21.1 degrees.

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
- Half field: 21.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 752.09 | 2.5 | 1.744 / 44.9 | element 1 |
| 2 | 43.606 | 12.88 | air |  |
| 3 | 58.619 | 7.49 | 1.8061 / 33.3 | element 2 |
| 4 | 859.851 | 8.85 | air |  |
| 5 | 68.831 | 7.08 | 1.497 / 81.6 | element 3 |
| 6 | -126.284 | 9.62 | air |  |
| 7 | -254.859 | 2 | 1.63854 / 55.5 | element 4 |
| 8 | 115.686 | 5.51 | air |  |
| 9 | infinity | 7.23 | air | stop |
| 10 | -36.167 | 1.4 | 1.76182 / 26.6 | element 5 |
| 11 | 143.88 | 8 | 1.497 / 81.6 | element 6 |
| 12 | -35.608 | 0.25 | air |  |
| 13 | 63.687 | 7 | 1.8061 / 40.7 | element 7 |
| 14 | -124.847 | 5.68 | air | asphere |
| 15 | -887.272 | 1.5 | 1.59551 / 39.2 | element 8 |
| 16 | 50.795 | 6.57 | air |  |
| 17 | 245.346 | 5.34 | 1.8061 / 33.3 | element 9 |
| 18 | -60.009 | 4.33 | air |  |
| 19 | -52.174 | 1.45 | 1.51742 / 52.2 | element 10 |
| 20 | 207.658 | 68.703986 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | 1.516E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.2 | mm | 0.361 | printed | TABLE-US-00033 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 68.7 | mm | 0.275 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
