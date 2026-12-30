# Miniature camera lens, 7 elements, 2.2 mm, f/2.07

- lens: US10845575B2/table-1
- source: US10845575B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.07
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 10 aspheric surfaces. The focal length is 2.2 mm at f/2.07, with a
half field of 94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Half field: 94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4930 | 1.26 | 1.7725 / 49.6 | element 1 |
| 2 | 3.1700 | 2.2251 | air |  |
| 3 | -55.8621 | 0.7 | 1.6204 / 60.3 | element 2 |
| 4 | 2.9010 | 0.4724 | air |  |
| 5 | 4.4159 | 2 | 1.632 / 23.0 | element 3, asphere |
| 6 | -8.5489 | 0.2 | air | asphere |
| 7 | -8.5000 | 0.8 | 1.632 / 23.0 | element 4, asphere |
| 8 | 10.3259 | 0.2 | air | asphere |
| 9 | infinity | 0.2 | air | stop |
| 10 | 9.4642 | 2.6 | 1.4971 / 81.5 | element 5, asphere |
| 11 | -2.9190 | 0.11 | air | asphere |
| 12 | 4.9209 | 3.1536 | 1.5311 / 55.7 | element 6, asphere |
| 13 | -4.9271 | 0.1 | air | asphere |
| 14 | -4.2500 | 0.95 | 1.632 / 23.0 | element 7, asphere |
| 15 | -27.4167 | 1.1415 | air | asphere |
| 16 | infinity | 0.8 | 1.5167 / 64.1 | filter or cover glass |
| 17 | infinity | 1.2769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.440136 | 5.715E-03 | -3.23E-05 | 1.63E-04 | -2.86E-05 |
| 6 | 6.848888 | 2.412E-02 | -4.66E-03 | 6.27E-04 | -4.6E-04 |
| 7 | 6.135658 | 1.0521E-02 | -7.76E-03 | 1.45E-04 | -3.2E-04 |
| 8 | 1.33456 | 2.348E-03 | -3.88E-03 | 1.091E-03 | -2.2E-04 |
| 10 | 15 | 6.184E-03 | -1.17E-03 | 0 | 0 |
| 11 | -2.49737 | -7.95E-03 | 6.52E-04 | 0 | 0 |
| 12 | -4.74098 | 3.907E-03 | -2.6E-04 | -5.16E-06 | 1.85E-07 |
| 13 | 0.30031 | -2.091E-02 | 4.831E-03 | -4.9E-04 | 2.37E-05 |
| 14 | 0.763848 | -9.8E-04 | 5.03E-04 | 1.71E-06 | 5.83E-06 |
| 15 | 18.52056 | 1.7304E-02 | -3.11E-03 | 2.86E-04 | -1.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.0537 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
