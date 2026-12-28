# Camera lens, 10 elements, 89.37 mm, f/2.88

- lens: US9201219B2/table-58
- source: US9201219B2
- example: Table 58, TABLE-US-00058 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.37
- f_number: 2.88
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 89.37 mm at f/2.88, with a
half field of 21.3 degrees.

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
- Half field: 21.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.398 | 2.5 | 1.70154 / 41.2 | element 1 |
| 2 | 37.772 | 16.03 | air |  |
| 3 | 57.814 | 6.31 | 1.80518 / 25.5 | element 2 |
| 4 | 282.286 | 3.27 | air |  |
| 5 | 60.821 | 7.41 | 1.497 / 81.6 | element 3 |
| 6 | -115.678 | 8.87 | air |  |
| 7 | -169.067 | 1.8 | 1.80518 / 25.5 | element 4 |
| 8 | 106.362 | 4.37 | air |  |
| 9 | infinity | 6.96 | air | stop |
| 10 | -34.513 | 2 | 1.7495 / 35 | element 5 |
| 11 | 274.491 | 8.64 | 1.497 / 81.6 | element 6 |
| 12 | -31.492 | 0.63 | air |  |
| 13 | 97.553 | 4.96 | 1.80139 / 45.5 | element 7 |
| 14 | -115.663 | 9.89 | air | asphere |
| 15 | -615.431 | 1.65 | 1.51742 / 52.2 | element 8 |
| 16 | 66.861 | 3.56 | air |  |
| 17 | 126.336 | 5.3 | 1.8061 / 33.3 | element 9 |
| 18 | -87.112 | 7.24 | air |  |
| 19 | -70.372 | 1.65 | 1.6727 / 32.2 | element 10 |
| 20 | 244.535 | 67.44279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 9.759E-07 | 2.538E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.37 | mm | 0.357 | printed | TABLE-US-00058 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.45 | mm | 0.27 | printed | TABLE-US-00058 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.3 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00058 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
