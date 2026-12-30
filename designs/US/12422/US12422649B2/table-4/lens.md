# Camera lens, 5 elements, 16.4703 mm, f/1.9952

- lens: US12422649B2/table-4
- source: US12422649B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.4703
- f_number: 1.9952
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 16.4703 mm at f/1.9952, with a half field of
15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.9952 (focal length divided by entrance pupil diameter).
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.4956 | 3.4377 | 1.59 / 61.16 | element 1, asphere |
| 2 | 7.1244 | 6.8007 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 22.1347 | 5 | 1.59 / 61.16 | element 2, asphere |
| 5 | -12.5192 | 0.1 | air | asphere |
| 6 | 11.8833 | 2.8782 | 1.50 / 81.59 | element 3 |
| 7 | -21.4162 | 4.8 | 1.67 / 32.18 | element 4 |
| 8 | 7.0570 | 0.7613 | air |  |
| 9 | 10.4380 | 5.29 | 1.75 / 35.02 | element 5 |
| 10 | 14.3501 | 0.5 | air |  |
| 11 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 2 | air |  |
| 13 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 1.1323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.7753 | -2.6377E-04 | -5.0004E-06 | 5.1806E-08 | -2.3218E-09 | 3.2511E-11 |
| 2 | -0.5435 | -4.958E-04 | -1.1727E-05 | 1.2197E-07 | -5.6165E-09 | 1.2706E-10 |
| 4 | 0 | -2.0567E-04 | -5.1327E-06 | -1.3783E-07 | 1.3012E-09 | -1.6459E-10 |
| 5 | 0 | -9.7421E-05 | -2.6929E-06 | -1.187E-07 | 2.019E-09 | -5.9585E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4703 | mm | 0.332 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.497 for 1.50 / 81.59, 1.517 for 1.52 /
  64.21, 1.589 for 1.59 / 61.16 the focal length is 16.37 mm and the rays meet; with the printed
  ones it is 16.2 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
