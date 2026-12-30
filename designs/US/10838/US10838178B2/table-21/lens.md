# Miniature camera lens, 6 elements, 1.377 mm, f/1.47

- lens: US10838178B2/table-21
- source: US10838178B2
- example: Table 11-1, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.377
- f_number: 1.47
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.377 mm at f/1.47, with a half field of 103 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.47 (focal length divided by entrance pupil diameter).
- Half field: 103 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.873 | 1.5 | 1.7725 / 49.62 | element 1 |
| 2 | 5.469 | 2.639 | air |  |
| 3 | 5000.000 | 0.71 | 1.544 / 55.5 | element 2, asphere |
| 4 | 2.843 | 2.625 | air | asphere |
| 5 | -4.945 | 2 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.900 | 3.122 | air | asphere |
| 7 | infinity | 0.894 | air | stop |
| 8 | 4.906 | 1.7 | 1.544 / 55.5 | element 4, asphere |
| 9 | -3.541 | 0.497 | air | asphere |
| 10 | -7.578 | 0.64 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.818 | 0.282 | air | asphere |
| 12 | 3.526 | 2.9 | 1.59201 / 67.02 | element 6, asphere |
| 13 | -3.077 | 0.16 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 2.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.9742E-03 | -1.1365E-04 | 2.2153E-06 | 8.9141E-09 | 0 |
| 4 | 0 | -1.7627E-03 | 1.4991E-03 | -5.3758E-04 | 9.0122E-05 | -6.8962E-06 |
| 5 | 0 | -3.8751E-03 | 5.2056E-04 | -1.2901E-04 | 7.6716E-06 | 0 |
| 6 | 0 | 5.4741E-04 | 7.5972E-05 | -1.1282E-05 | 1.1587E-06 | 0 |
| 8 | 0 | 3.7729E-03 | -2.9689E-04 | 2.5032E-04 | -2.7452E-05 | 0 |
| 9 | 0 | 2.2115E-02 | -5.375E-03 | 1.3425E-03 | -1.4308E-04 | 0 |
| 10 | 0 | -2.2913E-03 | -5.6631E-03 | 1.3669E-03 | -1.9033E-04 | 0 |
| 11 | 0 | -2.198E-02 | 6.2264E-04 | -2.9195E-05 | -1.7161E-05 | 0 |
| 12 | 0 | -6.8361E-03 | -8.8852E-05 | 6.7149E-05 | -4.5116E-06 | 0 |
| 13 | 0 | 7.0981E-03 | 2.9177E-04 | -1.9359E-05 | 1.5074E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.377 | mm | 0.00551 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
