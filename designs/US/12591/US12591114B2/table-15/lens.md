# Camera lens, 7 elements, 14.46 mm, f/1.645

- lens: US12591114B2/table-15
- source: US12591114B2
- example: Table 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.46
- f_number: 1.645
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd. from the patent "Optical lens assembly and
electronic device". It has 7 elements and 4 aspheric surfaces. The focal length is 14.46 mm at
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
| 1 | -19.5627 | 1.7534 | 1.63 / 35.71 | element 1 |
| 2 | 50.5661 | 1.3 | air |  |
| 3 | 19.2849 | 3.6768 | 1.68 / 31.09 | element 2, asphere |
| 4 | 70.1367 | 0.3124 | air | asphere |
| 5 | infinity | 0.3501 | air | stop in the patent, stop |
| 6 | 14.141 | 4.8294 | 1.44 / 95.1 | element 3 |
| 7 | -14.141 | 0.1 | air |  |
| 8 | 10.3861 | 3.4683 | 1.59 / 61.25 | element 4 |
| 9 | 44.4133 | 0.9 | 1.69 / 31.16 | element 5 |
| 10 | 8.5607 | 3.5122 | 1.69 / 53.35 | element 6 |
| 11 | 11.4416 | 1.856 | air |  |
| 12 | -91.6396 | 2.8916 | 1.68 / 31.09 | element 7, asphere |
| 13 | 18.1821 | 1 | air | asphere |
| 14 | infinity | 0.55 | 1.52 / 64.21 |  |
| 15 | infinity | 1.5749 | air |  |
| 16 | infinity | 0.5 | 1.52 / 64.21 |  |
| 17 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.9883 | -7.8123E-05 | -4.2778E-06 | -1.7038E-10 | 1.8096E-09 | -8.7209E-12 | -2.8868E-12 | 5.7061E-14 |
| 4 | -126.1065 | 5.166E-05 | -4.4125E-06 | 5.7603E-08 | -1.4782E-09 | 9.8617E-11 | -2.6412E-12 | 2.0821E-14 |
| 12 | 111.7484 | -2.1236E-03 | 4.6351E-06 | -2.6601E-06 | 1.7262E-07 | 2.3326E-09 | -4.2426E-10 | 7.1339E-12 |
| 13 | 0.4386 | -1.1904E-03 | -9.9344E-06 | 4.8754E-06 | -4.7095E-07 | 2.4134E-08 | -5.2654E-10 | 2.7616E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.46 | mm | 0.0578 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.75 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.5 deg | 4.0315 | mm | 0.0806 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `bf` (calculated 3.7721): BFL 3.75 is the sum of the table spacings from the
  last lens surface to the image plane; the paraxial focus lies slightly off that plane.
