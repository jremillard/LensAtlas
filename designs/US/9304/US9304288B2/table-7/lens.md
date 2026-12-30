# Miniature camera lens, 5 elements, 3.97 mm, f/2.68

- lens: US9304288B2/table-7
- source: US9304288B2
- example: TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.68
- half_field_deg: 37.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.97 mm at
f/2.68, with a half field of 37.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.68 (focal length divided by entrance pupil diameter).
- Half field: 37.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -1000.000 | 0.729 | 1.531 / 56.51 | element 1, asphere |
| 3 | -1.985 | 0.208 | air | asphere |
| 4 | 5.236 | 0.4 | 1.632 / 23.3 | element 2, asphere |
| 5 | 1.622 | 0.174 | air | asphere |
| 6 | 2.741 | 0.786 | 1.531 / 56.51 | element 3, asphere |
| 7 | 57.409 | 0.485 | air | asphere |
| 8 | -3.330 | 0.752 | 1.531 / 56.51 | element 4, asphere |
| 9 | -0.999 | 0.249 | air | asphere |
| 10 | 20.583 | 0.5 | 1.531 / 56.51 | element 5, asphere |
| 11 | 1.036 | 0.316 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.8048E-02 | -1.0367E-02 | 6.7176E-04 | -3.9965E-03 | 0 | 0 |
| 3 | 0 | 7.771E-02 | -1.1604E-01 | 9.9346E-02 | -4.4637E-02 | 0 | 0 |
| 4 | 0 | -3.8916E-03 | -2.5531E-02 | 2.4601E-02 | -2.6744E-02 | 0 | 0 |
| 5 | 0 | -1.7769E-01 | 1.1363E-01 | -6.7216E-02 | 8.196E-04 | 0 | 0 |
| 6 | 0 | -5.3826E-02 | 1.9384E-02 | 2.1282E-02 | -1.6061E-02 | 0 | 0 |
| 7 | 0 | -2.9277E-03 | -3.1692E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | 1.6411E-02 | 4.3711E-02 | -9.8955E-02 | 6.6148E-02 | -2.2249E-02 | 0 |
| 9 | -3.6247 | -6.4624E-02 | 6.551E-02 | -3.033E-02 | 8.4499E-03 | -8.1306E-04 | 0 |
| 10 | 0 | -9.6601E-02 | 2.8802E-02 | -6.5913E-03 | 8.4545E-04 | 0 | 0 |
| 11 | -5.7332 | -7.1532E-02 | 2.79E-02 | -8.5589E-03 | 1.6037E-03 | -1.7412E-04 | 8.3609E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
