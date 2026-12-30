# Wide-angle lens, 6 elements, 1.141 mm, f/2.03

- lens: US10838178B2/table-5
- source: US10838178B2
- example: Table 3-1, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.141
- f_number: 2.03
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.141 mm at f/2.03, with a half field of 88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.937 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.263 | 2.15 | air |  |
| 3 | 10.352 | 0.7 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.324 | 1.26 | air | asphere |
| 5 | -243790.064 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.694 | 0.872 | air | asphere |
| 7 | infinity | 0.116 | air | stop |
| 8 | 2.851 | 1.424 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.278 | 0.1 | air | asphere |
| 10 | -1.733 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.432 | 0.155 | air | asphere |
| 12 | 2.215 | 1.479 | 1.544 / 55.5 | element 6, asphere |
| 13 | -2.188 | 1.04 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.6676E-02 | -1.0209E-02 | 1.0479E-03 | -3.0852E-05 | 0 |
| 4 | -0.93475 | 5.1838E-02 | 4.1801E-02 | -3.1133E-02 | 4.5934E-03 | 0 |
| 5 | 0 | 1.7838E-02 | 8.8928E-03 | 8.0868E-04 | -4.7925E-04 | 0 |
| 6 | 0 | 1.2215E-02 | 2.0462E-02 | -1.1497E-02 | 4.118E-03 | 0 |
| 8 | 0 | 3.1883E-02 | -2.8153E-02 | 1.7771E-02 | -4.7762E-03 | 0 |
| 9 | 0 | 1.4297E-01 | -6.8417E-03 | -5.7196E-02 | 5.084E-02 | 0 |
| 10 | 0 | -3.0498E-02 | 6.4712E-02 | -1.0065E-01 | 5.1699E-02 | 0 |
| 11 | 0 | -1.2664E-01 | 7.6139E-02 | -3.1469E-02 | 5.864E-03 | 0 |
| 12 | 0 | -4.4685E-02 | 9.6822E-03 | -1.4143E-03 | -1.3653E-04 | 0 |
| 13 | -0.36435 | 4.2085E-02 | 7.3373E-03 | -6.3796E-03 | 2.6052E-03 | -3.9458E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.141 | mm | 0.00456 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
