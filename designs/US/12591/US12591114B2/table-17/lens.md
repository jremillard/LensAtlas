# Camera lens, 7 elements, 14.517 mm, f/1.645

- lens: US12591114B2/table-17
- source: US12591114B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.517
- f_number: 1.645
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd. from the patent "Optical lens assembly and
electronic device". It has 7 elements and 4 aspheric surfaces. The focal length is 14.517 mm at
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
| 1 | -19.6921 | 1.9977 | 1.63 / 35.71 | element 1 |
| 2 | 50.7814 | 1.3 | air |  |
| 3 | 19.3855 | 3.6768 | 1.68 / 31.09 | element 2, asphere |
| 4 | 58.8695 | 0.3124 | air | asphere |
| 5 | infinity | 0.3501 | air | stop in the patent, stop |
| 6 | 14.2056 | 4.9617 | 1.44 / 95.1 | element 3 |
| 7 | -14.2056 | 0.1 | air |  |
| 8 | 10.3555 | 3.4962 | 1.59 / 61.25 | element 4 |
| 9 | 36.5383 | 0.9 | 1.69 / 31.16 | element 5 |
| 10 | 8.5607 | 3.5122 | 1.69 / 53.35 | element 6 |
| 11 | 11.6616 | 1.9201 | air |  |
| 12 | -115.0595 | 3.0478 | 1.68 / 31.09 | element 7, asphere |
| 13 | 18.1402 | 1 | air | asphere |
| 14 | infinity | 0.55 | 1.52 / 64.21 |  |
| 15 | infinity | 1.5534 | air |  |
| 16 | infinity | 0.5 | 1.52 / 64.21 |  |
| 17 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.1907 | -8.0339E-05 | -4.2526E-06 | 1.1678E-09 | 1.8612E-09 | -7.1812E-12 | -2.7891E-12 | 6.1277E-14 |
| 4 | -114.2484 | 5.3348E-05 | -4.375E-06 | 5.9617E-08 | -1.3891E-09 | 1.021E-10 | -2.5134E-12 | 2.5355E-14 |
| 12 | 111.7484 | -1.9511E-03 | 1.1417E-05 | -2.7185E-06 | 1.474E-07 | 9.2394E-10 | -4.525E-10 | 1.1557E-11 |
| 13 | 3.8345 | -1.1148E-03 | -9.145E-06 | 4.8271E-06 | -4.7667E-07 | 2.39E-08 | -5.2999E-10 | 2.9502E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.517 | mm | 0.0581 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.728 | mm | 0.0149 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.5 deg | 4.0245 | mm | 0.0805 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `bf` (calculated 3.80604): BFL 3.728 is the sum of the table spacings from the
  last lens surface to the image plane; the paraxial focus lies slightly off that plane.
