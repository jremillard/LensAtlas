# Miniature camera lens, 3 elements, 2.25 mm, f/2.4

- lens: US10422978B2/table-1
- source: US10422978B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 2.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera lens". It has 3
elements and 6 aspheric surfaces. The focal length is 2.25 mm at f/2.4, with a half field of 37.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22155 | 0.438 | 1.5441 / 56.10 | element 1, asphere |
| 2 | -19.97764 | 0.01 | air | asphere |
| 3 | infinity | 0.368 | air | stop |
| 4 | -1.00580 | 0.426 | 1.6398 / 23.27 | element 2, asphere |
| 5 | -1.40181 | 0.321 | air | asphere |
| 6 | 0.76022 | 0.344 | 1.5441 / 56.10 | element 3, asphere |
| 7 | 0.71509 | 0.255 | air | asphere |
| 8 | infinity | 0.21 | 1.5168 / 56.17 | filter or cover glass |
| 9 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.422 | 1.1708E+00 | -6.394E+00 | 3.0929E+01 | -1.2541E+02 | 3.3424E+02 | -5.1755E+02 | 3.3648E+02 |
| 2 | 71.461 | -2.6386E-01 | -1.546E+00 | 2.4915E+01 | -2.724E+02 | 1.5562E+03 | -4.4848E+03 | 5.1349E+03 |
| 4 | 0.88254 | -4.34E-01 | 2.9404E+00 | -2.144E+01 | 1.594E+02 | -6.2045E+02 | 1.3535E+03 | -1.336E+03 |
| 5 | -21.236 | -1.9134E+00 | 8.8152E+00 | -3.4941E+01 | 1.0978E+02 | -2.1757E+02 | 2.5071E+02 | -1.2783E+02 |
| 6 | -4.2382 | -6.7362E-01 | 5.0868E-01 | 1.1691E-01 | -4.9E-01 | 3.452E-01 | -9.4615E-02 | 7.2669E-03 |
| 7 | -1.4632 | -1.081E+00 | 1.4832E+00 | -1.5239E+00 | 1.0849E+00 | -4.9808E-01 | 1.2788E-01 | -1.3492E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8.
