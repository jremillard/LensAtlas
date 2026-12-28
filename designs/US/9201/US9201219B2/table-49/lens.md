# Camera lens, 10 elements, 90.04 mm, f/2.88

- lens: US9201219B2/table-49
- source: US9201219B2
- example: Table 49, TABLE-US-00049 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.04
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.04 mm at f/2.88, with a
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
| 1 | 1977.748 | 2.5 | 1.8061 / 40.7 | element 1 |
| 2 | 47.374 | 11.87 | air |  |
| 3 | 64.269 | 7.09 | 1.8061 / 33.3 | element 2 |
| 4 | -893.056 | 3.58 | air |  |
| 5 | 66.415 | 10 | 1.497 / 81.6 | element 3 |
| 6 | -121.009 | 10.33 | air |  |
| 7 | -101.977 | 1.8 | 1.62004 / 36.3 | element 4 |
| 8 | 206.839 | 3.67 | air |  |
| 9 | infinity | 6.87 | air | stop |
| 10 | -32.907 | 2 | 1.6727 / 32.2 | element 5 |
| 11 | 716.307 | 7.88 | 1.497 / 81.6 | element 6 |
| 12 | -33.126 | 1.84 | air |  |
| 13 | 176.357 | 5.65 | 1.80139 / 45.5 | element 7 |
| 14 | -98.056 | 5.5 | air | asphere |
| 15 | -602.49 | 1.65 | 1.51742 / 52.2 | element 8 |
| 16 | 78.473 | 3.12 | air |  |
| 17 | 119.015 | 5.32 | 1.8045 / 39.6 | element 9 |
| 18 | -78.728 | 5.05 | air |  |
| 19 | -61.01 | 1.65 | 1.59551 / 39.2 | element 10 |
| 20 | 149.789 | 69.852993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 9.099E-07 | 2.694E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.04 | mm | 0.36 | printed | TABLE-US-00049 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 69.86 | mm | 0.279 | printed | TABLE-US-00049 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
