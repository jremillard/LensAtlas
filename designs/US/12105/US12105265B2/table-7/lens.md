# Camera lens, 7 elements, 2.673 mm, f/1.83

- lens: US12105265B2/table-7
- source: US12105265B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.673
- f_number: 1.83
- half_field_deg: 97.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Nanning) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 2.673 mm at f/1.83, with a half field of 97.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 97.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.14014 | 1 | 1.6510 / 56.24 | element 1 |
| 2 | 8.08847 | 5.567 | air |  |
| 3 | -8.72203 | 1.186 | 1.5831 / 59.37 | element 2, asphere |
| 4 | -10.73572 | 0.293 | air | asphere |
| 5 | -29.40532 | 1.274 | 1.6180 / 63.32 | element 3 |
| 6 | 4.98199 | 1.447 | air |  |
| 7 | 118.39558 | 3.791 | 1.8081 / 22.76 | element 4 |
| 8 | -10.91943 | 1.894 | air |  |
| 9 | infinity | 1.516 | air | stop |
| 10 | 8.02630 | 1.795 | 1.9591 / 17.47 | element 5 |
| 11 | 4.48000 | 5.571 | 1.5952 / 67.74 | element 6 |
| 12 | -6.70166 | 0.127 | air |  |
| 13 | 5.79762 | 3.111 | 1.5831 / 59.37 | element 7, asphere |
| 14 | 7.83168 | 1.702 | air | asphere |
| 15 | infinity | 0.4 | 1.5168 / 64.20 | filter or cover glass |
| 16 | infinity | 0.785 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.20 | filter or cover glass |
| 18 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.3156276E-03 | -3.6344213E-05 | 2.8306112E-07 | 1.3077852E-09 | -1.3743541E-11 | 1.5218248E-13 |
| 4 | 0 | 2.4638836E-03 | -3.2011495E-05 | 2.3595106E-07 | -2.0940165E-08 | 3.4937713E-10 | 8.5215433E-12 |
| 13 | 0.21829796 | -8.2730871E-04 | -2.2275287E-05 | -9.6586968E-07 | -1.3710673E-08 | 3.7150559E-10 | 3.4637898E-11 |
| 14 | 1.9080438 | -2.2884181E-04 | -6.3562126E-05 | -1.9807239E-07 | -1.6277323E-07 | -1.0992431E-09 | 6.1481692E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.673 | mm | 0.0107 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, none, 9, 10, 11, 12, 13, 14, 15, 16, 17.
