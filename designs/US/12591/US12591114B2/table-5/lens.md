# Camera lens, 7 elements, 15.87 mm, f/1.679

- lens: US12591114B2/table-5
- source: US12591114B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.87
- f_number: 1.679
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd. from the patent "Optical lens assembly and
electronic device". It has 7 elements and 4 aspheric surfaces. The focal length is 15.87 mm at
f/1.68, with a half field of 15 degrees.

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
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.1545 | 1.5 | 1.64 / 34.47 | element 1 |
| 2 | 29.3143 | 1.325 | air |  |
| 3 | 22.4413 | 3.5 | 1.69 / 31.08 | element 2, asphere |
| 4 | -70.5212 | 0.9161 | air | asphere |
| 5 | infinity | 0.1 | air | stop in the patent, stop |
| 6 | 17.665 | 4.3217 | 1.44 / 95.1 | element 3 |
| 7 | -17.665 | 1.7245 | air |  |
| 8 | 8.9136 | 4 | 1.58 / 59.46 | element 4 |
| 9 | 194.9548 | 0.8 | 1.69 / 31.16 | element 5 |
| 10 | 7.0895 | 2.146 | air |  |
| 11 | 8.6147 | 3.8638 | 1.68 / 55.56 | element 6 |
| 12 | 14.0321 | 1.9701 | air |  |
| 13 | -76.4746 | 1.733 | 1.69 / 31.08 | element 7, asphere |
| 14 | 32.1216 | 2.9441 | air | asphere |
| 15 | infinity | 1.05 | 1.52 / 64.21 |  |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.8271E-05 | 5.9776E-07 | -3.4406E-08 | 8.7411E-10 | -5.812E-12 | -4.3626E-14 | 0 |
| 4 | 0 | 4.1503E-05 | 2.7181E-07 | 1.4009E-08 | -1.1311E-09 | 3.6539E-11 | -3.9143E-13 | 0 |
| 13 | 99 | -2.0074E-03 | -2.9249E-05 | 6.1365E-06 | -8.2939E-07 | 6.4084E-08 | -2.5213E-09 | 3.9531E-11 |
| 14 | -62.8703 | -1.2996E-03 | -5.061E-05 | 9.4551E-06 | -9.5569E-07 | 5.7514E-08 | -1.8419E-09 | 2.4052E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.87 | mm | 0.0635 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 15 deg | 4.18 | mm | 0.0836 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `bf` (calculated 4.06036): BFL 4.12 is the sum of the table spacings from the
  last lens surface to the image plane; the paraxial focus lies slightly off that plane.
