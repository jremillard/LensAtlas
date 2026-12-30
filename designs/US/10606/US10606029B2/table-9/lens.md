# Miniature camera lens, 6 elements, 4.388 mm, f/2.2

- lens: US10606029B2/table-9
- source: US10606029B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.388
- f_number: 2.2
- half_field_deg: 41.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.388 mm at f/2.2, with a half field of
41.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 41.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.822 | 0.428 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.117 | 0.049 | air | asphere |
| 3 | 4.355 | 0.199 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.808 | 0.457 | air | asphere |
| 5 | 9.798 | 0.503 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -5.205 | 0.286 | air | asphere |
| 7 | -4.728 | 0.384 | 2.1021 / 16.77 | element 4, asphere |
| 8 | -7.411 | 0.39 | air | asphere |
| 9 | 3.177 | 0.437 | 1.7130 / 53.87 | element 5, asphere |
| 10 | 10.203 | 1.009 | air | asphere |
| 11 | -1.471 | 0.36 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -17.404 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.55091 | 1.4128E-03 | -1.2808E-03 | -3.952E-02 | -9.4477E-03 | 8.806E-03 | 3.0572E-02 | -3.0058E-02 |
| 2 | 4.822 | -1.3504E-01 | 1.0547E-01 | -3.8218E-02 | -3.8247E-02 | 9.8377E-03 | 8.1251E-03 | -9.5081E-03 |
| 3 | 13.181 | -1.4797E-01 | 1.8908E-01 | -5.373E-02 | -2.835E-02 | 4.0952E-03 | 1.0606E-02 | -1.4456E-02 |
| 4 | 5.3615 | -4.7204E-02 | 8.5902E-02 | -3.7929E-02 | 1.3997E-02 | -2.6316E-02 | 4.113E-02 | -3.7651E-02 |
| 5 | 0 | -6.3052E-02 | -1.8688E-02 | -2.0392E-02 | -2.3712E-02 | 2.7733E-02 | -1.8508E-02 | 1.2039E-02 |
| 6 | 7.2624 | -7.9629E-02 | -3.8335E-02 | 9.2043E-03 | 4.0173E-03 | -1.5151E-02 | 8.1609E-03 | -1.7263E-03 |
| 7 | -59.338 | -1.3114E-01 | 7.8421E-02 | -1.0999E-02 | -1.1186E-03 | 1.7105E-03 | -1.381E-03 | 2.7501E-04 |
| 8 | -66.635 | -1.0658E-01 | 5.637E-02 | -4.2838E-03 | -2.219E-03 | -1.8909E-05 | 1.9514E-04 | -3.0667E-05 |
| 9 | -1.1002 | -5.9437E-02 | -8.4025E-04 | -8.6528E-04 | -1.2355E-03 | 6.4394E-04 | -1.6901E-04 | 1.6702E-06 |
| 10 | 0 | 2.4103E-02 | -3.097E-02 | 8.9287E-03 | -1.5919E-03 | 1.7115E-04 | -1.5764E-05 | 1.1614E-06 |
| 11 | -1.2639 | 1.8938E-02 | -1.5456E-02 | 5.9659E-03 | -9.7101E-04 | 9.1685E-05 | -4.2522E-06 | -4.2666E-08 |
| 12 | -11.392 | 4.8847E-03 | -8.4754E-03 | 2.6839E-03 | -5.0412E-04 | 5.3226E-05 | -2.6836E-06 | 4.7876E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.388 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.49 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
