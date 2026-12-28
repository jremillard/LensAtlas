# Camera lens, 9 elements, 14.464 mm, f/1.645

- lens: US12591114B2/table-31
- source: US12591114B2
- example: Table 31, TABLE-US-00031 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.464
- f_number: 1.645
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd. from the patent "Optical lens assembly and
electronic device". It has 9 elements and 4 aspheric surfaces. The focal length is 14.464 mm at
f/1.65, with a half field of 17.8 degrees.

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
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.6921 | 1.9977 | 1.63 / 35.7 | element 1 |
| 2 | 50.7814 | 1.3 | air |  |
| 3 | 19.3855 | 3.6768 | 1.68 / 31.1 | element 2, asphere |
| 4 | 58.8745 | 0.3124 | air | asphere |
| 5 | infinity | 0.3301 | air | stop in the patent, stop |
| 6 | 14.2056 | 4.9617 | 1.44 / 95.1 | element 3 |
| 7 | -14.2056 | 0.1 | air |  |
| 8 | 10.3555 | 3.4962 | 1.59 / 61.2 | element 4 |
| 9 | 36.5383 | 0.005 | 1.54 / 56.1 | element 5 |
| 10 | 36.5383 | 0.9 | 1.69 / 31.2 | element 6 |
| 11 | 8.5607 | 0.005 | 1.54 / 56.1 | element 7 |
| 12 | 8.5607 | 3.5422 | 1.69 / 53.3 | element 8 |
| 13 | 11.6616 | 1.9201 | air |  |
| 14 | -115.0595 | 3.0458 | 1.68 / 31.1 | element 9, asphere |
| 15 | 18.1402 | 1 | air | asphere |
| 16 | infinity | 0.55 | 1.52 / 64.2 |  |
| 17 | infinity | 1.5534 | air |  |
| 18 | infinity | 0.5 | 1.52 / 64.2 |  |
| 19 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.1907 | -8.0339E-05 | -4.2526E-06 | 1.1678E-09 | 1.8612E-09 | -7.1812E-12 | -2.7891E-12 | 6.1277E-14 |
| 4 | -112.563 | 5.3348E-05 | -4.375E-06 | 5.9617E-08 | -1.3891E-09 | 1.021E-10 | -2.5134E-12 | 2.5355E-14 |
| 14 | 111.7484 | -1.9511E-03 | 1.1417E-05 | -2.7185E-06 | 1.474E-07 | 9.2394E-10 | -4.525E-10 | 1.1557E-11 |
| 15 | 3.8345 | -1.1148E-03 | -9.145E-06 | 4.8271E-06 | -4.7667E-07 | 2.39E-08 | -5.2999E-10 | 2.9502E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.464 | mm | 0.0579 | printed | TABLE-US-00031 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.728 | mm | 0.0149 | printed | TABLE-US-00031 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.8 deg | 4.689 | mm | 0.0938 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `bf` (calculated 3.74799): BFL 3.728 is the sum of the table spacings from the
  last lens surface to the image plane; the paraxial focus lies slightly off that plane.
