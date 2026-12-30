# Miniature camera lens, 6 elements, 1.045 mm, f/2.05

- lens: US10838178B2/table-13
- source: US10838178B2
- example: Table 7-1, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.045
- f_number: 2.05
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.045 mm at f/2.05, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.600 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.728 | 1.771 | air |  |
| 3 | 5000.000 | 0.582 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.541 | 1.3 | air | asphere |
| 5 | -3.051 | 1.345 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.126 | 0.384 | air | asphere |
| 7 | infinity | 0.584 | air | stop |
| 8 | 3.111 | 1.254 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.534 | 0.066 | air | asphere |
| 10 | -2.452 | 0.48 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.836 | 0.053 | air | asphere |
| 12 | 2.036 | 1.616 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.883 | 1.001 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.0699E-02 | -9.2638E-04 | 2.214E-05 | 3.0406E-06 |
| 4 | 0 | -8.9024E-03 | 4.358E-03 | -1.7244E-03 | -1.3503E-03 |
| 5 | 0 | -5.8009E-02 | 4.8223E-03 | 3.8441E-03 | -6.4467E-04 |
| 6 | 0 | -1.2365E-02 | 2.0117E-02 | -8.1333E-03 | 1.6764E-03 |
| 8 | 0 | -6.8753E-03 | 4.335E-03 | 8.8663E-03 | -3.4129E-03 |
| 9 | 0 | -5.2651E-02 | 9.5986E-02 | -3.0973E-02 | 3.2241E-03 |
| 10 | 0 | -1.4356E-01 | 8.0078E-02 | -3.04E-02 | 9.7771E-04 |
| 11 | 0 | -9.4785E-02 | 2.2268E-02 | -8.0751E-03 | 4.6429E-04 |
| 12 | 0 | -8.0829E-02 | 2.594E-02 | -7.0775E-03 | 4.997E-04 |
| 13 | 0 | 1.1293E-02 | 1.6412E-03 | 2.0493E-03 | 4.8272E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.045 | mm | 0.00418 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 13 is 1.6412E-03, the patent text has 1.6412E-02. Only so do the
  rays of the whole field meet (blur 387 before, 10 micrometers after, summed over five field
  angles).
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
