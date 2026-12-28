# Camera lens, 9 elements, 21.6 mm, f/3.3

- lens: US7411746B2/table-22
- source: US7411746B2
- example: Table 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.6
- f_number: 3.3
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 21.6 mm at f/3.3, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.807 | 2.77 | 1.76435 / 50.1 | element 1 |
| 2 | 101.901 | 0.58 | air |  |
| 3 | 20.842 | 1.1 | 1.834 / 42.8 | element 2 |
| 4 | 8.442 | 6.62 | air |  |
| 5 | 50.37 | 1 | 1.71963 / 54.5 | element 3 |
| 6 | 7.968 | 3.17 | 1.74397 / 31.2 | element 4 |
| 7 | -104.347 | 1.819 | air |  |
| 8 | infinity | 1.501 | air | stop in the patent, stop |
| 9 | -16.22 | 4.71 | 1.76211 / 27.3 | 8 in the patent, element 5 |
| 10 | -7.4 | 1 | 1.847 / 25.2 | 9 in the patent, element 6 |
| 11 | 46.49 | 3.31 | 1.61945 / 63.7 | 10 in the patent, element 7 |
| 12 | -18.228 | 0.2 | air | 11 in the patent |
| 13 | -343.57 | 0.1 | 1.52972 / 42.7 | 12 in the patent, element 8, asphere |
| 14 | -265.439 | 3.44 | 1.72882 / 53.3 | 13 in the patent, element 9 |
| 15 | -14.962 | 36.704686 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | -4.4119E-05 | 8.688E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6 | mm | 0.0864 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.7 | mm | 0.147 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
