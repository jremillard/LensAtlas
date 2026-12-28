# Camera lens, 10 elements, 90.05 mm, f/2.88

- lens: US9201219B2/table-76
- source: US9201219B2
- example: Table 76, TABLE-US-00076 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.05
- f_number: 2.88
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Close-distance correcting lens
system". It has 10 elements and one aspheric surface. The focal length is 90.05 mm at f/2.88, with a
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
| 1 | 1237.863 | 2.1 | 1.8061 / 40.7 | element 1 |
| 2 | 42.391 | 10.63 | air |  |
| 3 | 60.652 | 6.62 | 1.8061 / 33.3 | element 2 |
| 4 | -217.593 | 3.03 | air |  |
| 5 | 59.015 | 9 | 1.48749 / 70.4 | element 3 |
| 6 | -111.786 | 6.01 | air |  |
| 7 | -106.004 | 2.32 | 1.7495 / 35.3 | element 4 |
| 8 | 116.344 | 4.65 | air |  |
| 9 | infinity | 7.23 | air | stop |
| 10 | -34.53 | 2 | 1.68893 / 31.2 | element 5 |
| 11 | 205.036 | 8.53 | 1.497 / 81.6 | element 6 |
| 12 | -34.186 | 1.66 | air |  |
| 13 | 164.19 | 5.34 | 1.80139 / 45.5 | element 7 |
| 14 | -82.539 | 5.5 | air | asphere |
| 15 | 799.831 | 2.08 | 1.762 / 40.1 | element 8 |
| 16 | 54.121 | 3.19 | air |  |
| 17 | 61.84 | 6.24 | 1.8061 / 33.3 | element 9 |
| 18 | -85.825 | 5.78 | air |  |
| 19 | -67.931 | 1.69 | 1.6727 / 32.2 | element 10 |
| 20 | 131.352 | 70.747995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 8.54E-07 | 3.276E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.05 | mm | 0.36 | printed | TABLE-US-00076 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 70.75 | mm | 0.283 | printed | TABLE-US-00076 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.2 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00076 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
