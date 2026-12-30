# Wide-angle lens, 6 elements, 1.043 mm, f/2.05

- lens: US10877251B2/table-3
- source: US10877251B2
- example: Table 2-1, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.043
- f_number: 2.05
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.043 mm at f/2.05, with a half field of 88 degrees.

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
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.333 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.500 | 1.506 | air |  |
| 3 | 788.466 | 0.75 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.353 | 1.823 | air | asphere |
| 5 | 631.848 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.925 | 0.6 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 2.618 | 1.074 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.287 | 0.1 | air | asphere |
| 10 | -1.594 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.040 | 0.102 | air | asphere |
| 12 | 2.138 | 1.531 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.829 | 1.112 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.7087E-02 | -1.2503E-02 | 1.0475E-03 | -3.1371E-05 | 0 |
| 4 | -0.648534 | 9.624E-02 | 5.3265E-02 | -1.7074E-02 | -3.5952E-03 | 0 |
| 5 | 0 | 6.1131E-03 | -3.4309E-03 | 5.5502E-04 | -2.3927E-03 | 0 |
| 6 | 0 | -1.0565E-03 | -1.1826E-03 | -4.5452E-03 | 1.6221E-03 | 0 |
| 8 | 0 | 1.7645E-02 | -2.6672E-02 | 1.9276E-02 | -1.2335E-02 | 0 |
| 9 | 0 | 1.5236E-01 | -1.1611E-02 | -5.4865E-02 | 4.843E-02 | 0 |
| 10 | 0 | -2.3043E-02 | 8.5398E-02 | -9.933E-02 | 5.5748E-02 | 0 |
| 11 | 0 | -1.5042E-01 | 8.1235E-02 | -2.8047E-02 | 4.6201E-03 | 0 |
| 12 | 0 | -5.8688E-02 | 7.4576E-03 | 1.5404E-03 | -6.7885E-04 | 0 |
| 13 | 0 | 4.9034E-02 | 1.6392E-02 | -8.4277E-03 | 2.0683E-03 | 2.9353E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.043 | mm | 0.00417 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of surface 4 is -3.5952E-03, the patent text has 3.5952E-03. Only so do
  the rays of the whole field meet.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
