# Camera lens, 16 elements, 91.68 mm, f/1.44

- lens: US11061207B2/example-3
- source: US11061207B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 91.68
- f_number: 1.44
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements and 4 aspheric surfaces. The focal length is 91.68 mm at f/1.44, with a half field of
17.2 degrees.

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
- Half field: 17.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.4427 | 4.9 | 1.95906 / 17.47 | element 1 |
| 2 | 120.7839 | 0.72 | air |  |
| 3 | 114.7808 | 6 | 1.43875 / 94.66 | element 2 |
| 4 | 635.1184 | 0.5 | air |  |
| 5 | 44.8054 | 11.02 | 1.6779 / 55.34 | element 3 |
| 6 | 263.6156 | 2.06 | 1.80518 / 25.42 | element 4 |
| 7 | 37.4765 | 6.33 | air |  |
| 8 | 114.1259 | 1.71 | 1.84666 / 23.78 | element 5 |
| 9 | 62.392 | 4.14 | air |  |
| 10 | infinity | 18.36 | air | stop |
| 11 | -43.3295 | 2.8 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -55.7487 | 2 | air | asphere |
| 13 | -93.1619 | 2.01 | 1.51742 / 52.43 | element 7 |
| 14 | 111.0653 | 8.7 | 1.755 / 52.32 | element 8 |
| 15 | -62.6414 | 2 | air |  |
| 16 | -47.1975 | 3.52 | 1.58144 / 40.75 | element 9 |
| 17 | 63.7514 | 12.41 | 1.60311 / 60.64 | element 10 |
| 18 | -83.8924 | 0.3 | air |  |
| 19 | 1462.5812 | 9.32 | 1.59522 / 67.73 | element 11 |
| 20 | -50.1714 | 1.7 | air |  |
| 21 | 155.9971 | 11.13 | 1.618 / 63.33 | element 12 |
| 22 | -57.5258 | 1.71 | 1.72825 / 28.46 | element 13 |
| 23 | -246.6476 | 0.1 | air |  |
| 24 | 164.3402 | 8.23 | 2.00272 / 19.32 | element 14 |
| 25 | -82.5034 | 2.01 | 1.7495 / 35.33 | element 15 |
| 26 | 53.9988 | 6.44 | air |  |
| 27 | 260.0161 | 3.02 | 1.68948 / 31.02 | element 16, asphere |
| 28 | 74.6498 | 25.5 | air | asphere |
| 29 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 8.5561518E-06 | 5.1398665E-08 | 1.0894411E-08 | 1.4346956E-10 | -9.1281812E-12 | -5.8628075E-13 | -1.6582545E-14 |
| 12 | 0 | 1.212344E-05 | 2.6736643E-08 | 1.3700993E-08 | 2.0020644E-10 | -9.5394724E-12 | -6.4448811E-13 | -1.7496621E-14 |
| 27 | 0 | -1.6146774E-05 | 2.5003537E-07 | 1.4381051E-08 | -2.8703685E-10 | 6.4989262E-12 | 4.9254012E-14 | -9.5782127E-15 |
| 28 | 0 | -1.537283E-05 | 1.9374519E-07 | 2.0818481E-08 | -3.0135642E-10 | -4.9042963E-12 | 9.5377905E-14 | 2.9049292E-15 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | -3.582743E-16 | -8.2315072E-18 | 1.1923018E-18 | 6.3247475E-20 | 2.607715E-21 | 2.8871637E-23 | -5.6518832E-24 |
| 12 | 1.9792255E-16 | 1.7838262E-17 | 1.2612032E-18 | 3.1659589E-20 | -1.3001518E-21 | -1.1542345E-22 | -1.7002657E-24 |
| 27 | -3.7783369E-16 | -1.1888951E-17 | 2.7938055E-19 | 3.4825256E-20 | -1.3457714E-22 | 1.6630771E-23 | 3.7946948E-25 |
| 28 | 2.0676125E-16 | -1.4313883E-17 | -1.0883303E-18 | -9.2743651E-21 | 1.0590982E-21 | 8.7169301E-23 | 2.5391756E-24 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | -3.7383857E-25 | 1.1415152E-27 | 4.878397E-28 |
| 12 | 2.455032E-25 | -5.2443156E-27 | 1.4280366E-28 |
| 27 | -5.9493408E-26 | 0 | 0 |
| 28 | -1.8056199E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.68 | mm | 0.367 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
