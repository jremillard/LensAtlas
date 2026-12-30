# Wide-angle lens, 6 elements, 4.24 mm, f/2.99

- lens: US11899179B2/table-9
- source: US11899179B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.99
- half_field_deg: 77.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.24 mm at f/2.99, with a
half field of 77.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.99 (focal length divided by entrance pupil diameter).
- Half field: 77.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.2950 | 2.1798 | 1.54 / 55.6 | element 1, asphere |
| 2 | 4.3177 | 1.988 | air | asphere |
| 3 | 4.9971 | 1.092 | 1.65 / 23.5 | element 2, asphere |
| 4 | 4.5597 | 1.3715 | air | asphere |
| 5 | infinity | -0.0852 | air | stop |
| 6 | 8.5551 | 2.6574 | 1.55 / 56.1 | element 3, asphere |
| 7 | -5.4983 | 0.8784 | air | asphere |
| 8 | 10.2144 | 2.7418 | 1.58 / 61.1 | element 4, asphere |
| 9 | -5.7142 | 0.1536 | air | asphere |
| 10 | -7.6317 | 0.8 | 1.67 / 20.3 | element 5, asphere |
| 11 | 14.4958 | 0.8389 | air | asphere |
| 12 | 4.2955 | 2.6841 | 1.54 / 55.6 | element 6, asphere |
| 13 | 5.2357 | 0.671 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 1.5574E-03 | -8.8113E-05 | 3.1324E-06 | -6.8182E-08 | 8.9365E-10 | -6.5157E-12 | 2.0322E-14 |
| 2 | -1.1623 | 6.792E-03 | -9.8959E-04 | 2.8064E-04 | -5.6756E-05 | 6.4112E-06 | -3.631E-07 | 7.9071E-09 |
| 3 | 1.1923 | 5.677E-03 | 1.2126E-05 | 3.5324E-04 | -2.3332E-04 | 6.457E-05 | -8.9495E-06 | 4.5736E-07 |
| 4 | 1.5475 | 1.5809E-02 | 2.1213E-03 | 9.4017E-04 | -1.4197E-03 | 8.4181E-04 | -2.2513E-04 | 2.1806E-05 |
| 6 | 9.7713 | 1.1007E-04 | 1.6933E-02 | -4.0154E-02 | 5.3487E-02 | -3.9543E-02 | 1.5168E-02 | -2.3459E-03 |
| 7 | -1.7159 | -4.3795E-03 | 1.1356E-03 | 1.493E-05 | -1.5204E-04 | 6.7403E-05 | -1.1572E-05 | 7.5241E-07 |
| 8 | -0.4628 | -4.6497E-03 | 1.1123E-03 | -1.7802E-04 | 1.8526E-05 | -1.2292E-06 | 4.9647E-08 | -1.0041E-09 |
| 9 | -0.2337 | -1.0755E-02 | 2.4668E-03 | -2.8489E-04 | 1.6847E-05 | -6.3743E-07 | 2.5926E-08 | -7.6492E-10 |
| 10 | -3.7765 | -4.7673E-03 | 6.0862E-04 | -1.0282E-04 | 2.2972E-07 | 5.3412E-07 | -2.3589E-08 | 2.9492E-10 |
| 11 | 7.7413 | -2.2103E-03 | 4.1614E-04 | -1.0104E-04 | 1.0553E-05 | -5.7521E-07 | 1.6189E-08 | -1.8751E-10 |
| 12 | -0.6444 | -1.422E-02 | 1.1562E-03 | -6.8399E-05 | 2.7882E-06 | -7.2638E-08 | 1.0529E-09 | -6.3664E-12 |
| 13 | -0.5571 | -6.2637E-03 | 2.3216E-04 | -3.8384E-06 | -2.6852E-07 | 1.7155E-08 | -3.9148E-10 | 3.2518E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.0733 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 77.4 deg | 5.96 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (4.305 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
