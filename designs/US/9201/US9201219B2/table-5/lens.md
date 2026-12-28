# Camera lens, 11 elements, 90.45 mm, f/2.87

- lens: US9201219B2/table-5
- source: US9201219B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.45
- f_number: 2.87
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 11 elements and one aspheric surface. The focal length is 90.45 mm at f/2.87, with a
half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 473.951 | 2 | 1.6968 / 55.5 | element 1 |
| 2 | 42.407 | 15.52 | air |  |
| 3 | 56.655 | 7.09 | 1.834 / 37.3 | element 2 |
| 4 | 617.022 | 4.08 | air |  |
| 5 | 81.434 | 8.29 | 1.497 / 81.6 | element 3 |
| 6 | -137.766 | 6.93 | air |  |
| 7 | -338.338 | 1.45 | 1.69895 / 30 | element 4 |
| 8 | 31.51 | 5.32 | 1.80518 / 25.5 | element 5 |
| 9 | 85.195 | 5.88 | air |  |
| 10 | infinity | 7.05 | air | stop |
| 11 | -39.794 | 2 | 1.7552 / 27.5 | element 6 |
| 12 | 67.154 | 9.2 | 1.497 / 81.6 | element 7 |
| 13 | -37.583 | 1.4 | air |  |
| 14 | 50.849 | 6.04 | 1.80101 / 40.9 | element 8 |
| 15 | -174.666 | 5.68 | air | asphere |
| 16 | -4275.941 | 1.5 | 1.6727 / 32.2 | element 9 |
| 17 | 44.71 | 5.16 | air |  |
| 18 | 137.335 | 5.35 | 1.80518 / 25.5 | element 10 |
| 19 | -73.119 | 5.11 | air |  |
| 20 | -104.08 | 1.45 | 1.70154 / 41.2 | element 11 |
| 21 | 145.257 | 66.757455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | 1.916E-06 | -9.666E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.45 | mm | 0.362 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.76 | mm | 0.267 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.0 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
