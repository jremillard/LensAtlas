# Camera lens, 10 elements, 89.42 mm, f/2.88

- lens: US9201219B2/table-79
- source: US9201219B2
- example: Table 79, TABLE-US-00079 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.42
- f_number: 2.88
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.42 mm at f/2.88, with a
half field of 21.4 degrees.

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
- Half field: 21.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2000 | 2.1 | 1.8042 / 46.5 | element 1 |
| 2 | 41.936 | 11.95 | air |  |
| 3 | 62.301 | 6.62 | 1.834 / 37.3 | element 2 |
| 4 | -244.596 | 3.03 | air |  |
| 5 | 58.976 | 9 | 1.497 / 81.6 | element 3 |
| 6 | -112.192 | 6 | air |  |
| 7 | -109.325 | 2.32 | 1.70154 / 41.2 | element 4 |
| 8 | 102.768 | 4.19 | air |  |
| 9 | infinity | 8.34 | air | stop |
| 10 | -34.405 | 2 | 1.71736 / 29.5 | element 5 |
| 11 | 1257.628 | 8.53 | 1.497 / 81.6 | element 6 |
| 12 | -33.94 | 0.33 | air |  |
| 13 | 167.258 | 5.34 | 1.80139 / 45.5 | element 7 |
| 14 | -84.808 | 5.5 | air | asphere |
| 15 | 240.443 | 2 | 1.72342 / 38 | element 8 |
| 16 | 53.119 | 4.71 | air |  |
| 17 | 58.351 | 6.24 | 1.64769 / 33.8 | element 9 |
| 18 | -82.972 | 6.82 | air |  |
| 19 | -65.134 | 1.69 | 1.62004 / 36.3 | element 10 |
| 20 | 130.44 | 67.68332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 9.994E-07 | 4.657E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.42 | mm | 0.358 | printed | TABLE-US-00079 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.69 | mm | 0.271 | printed | TABLE-US-00079 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.4 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00079 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
