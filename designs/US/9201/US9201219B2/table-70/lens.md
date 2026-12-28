# Camera lens, 10 elements, 90.23 mm, f/2.88

- lens: US9201219B2/table-70
- source: US9201219B2
- example: Table 70, TABLE-US-00070 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.23
- f_number: 2.88
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.23 mm at f/2.88, with a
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
| 1 | 703.402 | 2.5 | 1.83481 / 42.7 | element 1 |
| 2 | 47.731 | 11.46 | air |  |
| 3 | 59.24 | 7.47 | 1.8061 / 33.3 | element 2 |
| 4 | -1086.874 | 3.02 | air |  |
| 5 | 66.76 | 11 | 1.497 / 81.6 | element 3 |
| 6 | -127.022 | 6.29 | air |  |
| 7 | -111.96 | 1.8 | 1.56732 / 42.8 | element 4 |
| 8 | 108.311 | 5.4 | air |  |
| 9 | infinity | 10.55 | air | stop |
| 10 | -31.687 | 2 | 1.69895 / 30 | element 5 |
| 11 | 159.164 | 8.64 | 1.497 / 81.6 | element 6 |
| 12 | -31.846 | 0.25 | air |  |
| 13 | 66.774 | 4.96 | 1.80139 / 45.5 | element 7 |
| 14 | -154.236 | 5.5 | air | asphere |
| 15 | 292.195 | 1.65 | 1.69895 / 30 | element 8 |
| 16 | 52.984 | 4.05 | air |  |
| 17 | 117.847 | 5.3 | 1.80518 / 25.5 | element 9 |
| 18 | -70.243 | 4.89 | air |  |
| 19 | -59.221 | 1.65 | 1.6398 / 34.6 | element 10 |
| 20 | 142.919 | 68.913713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 1.254E-06 | -2.444E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.23 | mm | 0.361 | printed | TABLE-US-00070 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 68.91 | mm | 0.276 | printed | TABLE-US-00070 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00070 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
