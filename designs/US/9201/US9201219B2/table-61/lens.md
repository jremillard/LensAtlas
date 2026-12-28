# Camera lens, 10 elements, 89.99 mm, f/2.88

- lens: US9201219B2/table-61
- source: US9201219B2
- example: Table 61, TABLE-US-00061 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.99
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.99 mm at f/2.88, with a
half field of 21.2 degrees.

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
- Half field: 21.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 350.638 | 2.5 | 1.713 / 53.9 | element 1 |
| 2 | 41.817 | 13.01 | air |  |
| 3 | 58.203 | 7.06 | 1.834 / 37.3 | element 2 |
| 4 | 782.988 | 4.08 | air |  |
| 5 | 64.861 | 11 | 1.497 / 81.6 | element 3 |
| 6 | -121.379 | 7.52 | air |  |
| 7 | -139.008 | 1.8 | 1.69895 / 30 | element 4 |
| 8 | 113.364 | 5.49 | air |  |
| 9 | infinity | 6.26 | air | stop |
| 10 | -36.57 | 2 | 1.8061 / 33.3 | element 5 |
| 11 | 269.178 | 8.64 | 1.497 / 81.6 | element 6 |
| 12 | -33.267 | 0.25 | air |  |
| 13 | 99.829 | 4.96 | 1.80101 / 40.9 | element 7 |
| 14 | -110.071 | 8.1 | air | asphere |
| 15 | -1728.669 | 1.65 | 1.54814 / 45.8 | element 8 |
| 16 | 70.447 | 3.34 | air |  |
| 17 | 118.91 | 5.3 | 1.834 / 37.3 | element 9 |
| 18 | -78.477 | 5.09 | air |  |
| 19 | -60.343 | 1.65 | 1.59551 / 39.2 | element 10 |
| 20 | 138.948 | 67.783045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 9.125E-07 | 2.098E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.99 | mm | 0.36 | printed | TABLE-US-00061 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.78 | mm | 0.271 | printed | TABLE-US-00061 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00061 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
