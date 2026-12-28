# Wide-angle lens, 5 elements, 4 mm, f/1.61

- lens: US12704698B2/table-1
- source: US12704698B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.61
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by DENSO CORPORATION from the patent "Imaging optical system". It has 5 elements
and 10 aspheric surfaces. The focal length is 4 mm at f/1.61, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.707 | 1 | 1.545 / 56.003 | element 1, asphere |
| 2 | 3.044 | 4.603 | air | asphere |
| 3 | -10.542 | 3.502 | 1.64 / 23.529 | element 2, asphere |
| 4 | -7.129 | 1.574 | air | asphere |
| 5 | infinity | 0.231 | air | stop |
| 6 | 10.548 | 2.949 | 1.545 / 56.003 | element 3, asphere |
| 7 | -6.983 | 1.603 | air | asphere |
| 8 | -9.438 | 0.798 | 1.661 / 20.373 | element 4, asphere |
| 9 | 5.821 | 0.238 | air | asphere |
| 10 | 8.706 | 3.748 | 1.729 / 54.041 | element 5, asphere |
| 11 | -6.005 | 1 | air | asphere |
| 12 | infinity | 0.4 | 1.517 / 64.167 |  |
| 13 | infinity | 4.956 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1153E-03 | 1.8662E-05 | -1.5608E-07 | 5.7705E-10 |
| 2 | -1.1083 | 1.6804E-03 | -2.0942E-05 | -6.419E-07 | -1.554E-08 |
| 3 | 0 | -2.4535E-04 | -3.5477E-05 | -5.1714E-06 | 2.4256E-07 |
| 4 | 0 | 1.7787E-03 | -1.2103E-04 | 5.3616E-06 | -6.2507E-08 |
| 6 | 0 | 2.9194E-03 | -1.9054E-04 | 1.2365E-05 | -5.66E-07 |
| 7 | 0 | 2.6132E-03 | -2.4744E-04 | 1.6245E-05 | -7.1955E-07 |
| 8 | 0 | -4.1119E-03 | -1.4316E-04 | 1.1572E-05 | -4.1174E-07 |
| 9 | 0 | -6.3071E-03 | 3.3489E-04 | -1.3192E-05 | 1.851E-07 |
| 10 | 0 | -1.6459E-03 | 8.4131E-05 | -2.8533E-06 | 5.1154E-08 |
| 11 | 0 | 6.4017E-04 | 1.3554E-05 | 4.46E-07 | 4.0801E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
