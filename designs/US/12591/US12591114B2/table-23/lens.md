# Camera lens, 7 elements, 14.435 mm, f/1.645

- lens: US12591114B2/table-23
- source: US12591114B2
- example: Table 23, TABLE-US-00023 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.435
- f_number: 1.645
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd. from the patent "Optical lens assembly and
electronic device". It has 7 elements and 4 aspheric surfaces. The focal length is 14.435 mm at
f/1.65, with a half field of 15.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.0378 | 2.0356 | 1.63 / 35.71 | element 1 |
| 2 | 90.359 | 1.3 | air |  |
| 3 | 39.6428 | 4.0336 | 1.68 / 31.09 | element 2, asphere |
| 4 | -81.6552 | 0.3124 | air | asphere |
| 5 | infinity | 0.303 | air | stop in the patent, stop |
| 6 | 13.3886 | 5.0337 | 1.44 / 95.1 | element 3 |
| 7 | -13.3886 | 0.1 | air |  |
| 8 | 12.1937 | 2.5963 | 1.59 / 61.25 | element 4 |
| 9 | 72.4279 | 0.9 | 1.69 / 31.16 | element 5 |
| 10 | 9.732 | 4.0157 | 1.69 / 53.35 | element 6 |
| 11 | 10.9907 | 1.7947 | air |  |
| 12 | -96.0347 | 2.9347 | 1.68 / 31.09 | element 7, asphere |
| 13 | 18.6062 | 1 | air | asphere |
| 14 | infinity | 0.55 | 1.52 / 64.21 |  |
| 15 | infinity | 1.599 | air |  |
| 16 | infinity | 0.5 | 1.52 / 64.21 |  |
| 17 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21.4 | -1.433E-04 | -6.2796E-06 | 9.1669E-08 | -2.5156E-11 | -6.3307E-11 | 6.2426E-13 | 3.601E-14 |
| 4 | 90.3151 | -4.0975E-05 | -3.5927E-06 | 1.3933E-07 | -2.9167E-09 | 4.8797E-11 | -8.5504E-13 | 2.4389E-14 |
| 12 | 90.6595 | -1.927E-03 | 2.9788E-05 | -6.1005E-06 | 3.0942E-07 | 9.8562E-09 | -1.4336E-09 | 2.8091E-11 |
| 13 | 9.4064 | -1.1456E-03 | -1.7175E-05 | 5.2293E-06 | -5.1668E-07 | 2.5392E-08 | -4.9374E-10 | -6.3824E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.435 | mm | 0.0577 | printed | TABLE-US-00023 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.774 | mm | 0.0151 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.5 deg | 4.0425 | mm | 0.0809 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
