# Miniature camera lens, 6 elements, 5.57 mm, f/1.85

- lens: US10678021B2/example-1
- source: US10678021B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 1.85
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.57 mm at f/1.85, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.695 | air | stop |
| 2 | 1.8498 | 0.8998 | 1.544 / 55.86 | element 1, asphere |
| 3 | 11.5184 | 0.064 | air | asphere |
| 4 | 12.2479 | 0.272 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.971 | 0.5502 | air | asphere |
| 6 | 154.0651 | 0.314 | 1.661 / 20.37 | element 3, asphere |
| 7 | -199.7972 | 0.1754 | air | asphere |
| 8 | -4.8959 | 0.6914 | 1.535 / 55.66 | element 4, asphere |
| 9 | -3.3581 | 0.5903 | air | asphere |
| 10 | 11.6768 | 0.5199 | 1.661 / 20.37 | element 5, asphere |
| 11 | 36.9238 | 0.351 | air | asphere |
| 12 | 14.2736 | 0.5696 | 1.535 / 55.66 | element 6, asphere |
| 13 | 2.2692 | 0.129 | air | asphere |
| 14 | infinity | 0.11 | 1.515 / 57 |  |
| 15 | infinity | 0.945 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.559581E-04 | 6.442845E-03 | -4.40857E-03 | 1.764813E-03 | -3.511485E-04 | 2.50999E-04 | -9.457196E-05 |
| 3 | 0 | 2.559E-02 | -9.383953E-02 | 1.662446E-01 | -1.59396E-01 | 8.605984E-02 | -2.443979E-02 | 2.829188E-03 |
| 4 | 0 | 2.284504E-02 | -5.529928E-02 | 1.047506E-01 | -9.850767E-02 | 5.22697E-02 | -1.411061E-02 | 1.565588E-03 |
| 5 | 0 | 2.682232E-02 | -4.032163E-04 | 2.178822E-02 | -3.805573E-02 | 6.428401E-02 | -5.239218E-02 | 1.777256E-02 |
| 6 | 0 | -4.172539E-02 | -8.424975E-02 | 1.023932E-01 | -6.369973E-02 | -1.820655E-02 | 4.003634E-02 | -1.210243E-02 |
| 7 | 0 | -3.027155E-02 | -8.717156E-02 | 1.018458E-01 | -6.930064E-02 | 2.755993E-02 | -3.313245E-03 | -3.868398E-04 |
| 8 | 0 | 1.039403E-02 | -5.50997E-02 | 4.845284E-02 | 1.374759E-02 | -3.091849E-02 | 1.54168E-02 | -3.733299E-03 |
| 9 | -4.4 | -1.50598E-02 | -3.348522E-02 | 4.15951E-02 | -1.551296E-02 | 2.268646E-03 | 1.06662E-05 | -3.852843E-05 |
| 10 | 0 | 3.853971E-02 | -9.895048E-02 | 6.227574E-02 | -2.326417E-02 | 5.700107E-03 | -9.581516E-04 | 1.025728E-04 |
| 11 | 0 | 7.933503E-02 | -1.122584E-01 | 6.251712E-02 | -2.13062E-02 | 4.797404E-03 | -7.250518E-04 | 7.094787E-05 |
| 12 | 0 | -1.001545E-01 | 2.612098E-02 | -3.505904E-03 | 2.777474E-04 | -1.172069E-05 | 1.105851E-07 | 9.585782E-09 |
| 13 | -11.30349 | -6.446041E-02 | 1.846708E-02 | -2.62724E-03 | -4.185365E-05 | 7.376613E-05 | -1.159327E-05 | 8.743948E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 4.560274E-04 | -2.251891E-05 |
| 9 | 3.398593E-06 | -6.292081E-08 |
| 10 | -5.286202E-06 | 3.802779E-08 |
| 11 | -4.042592E-06 | 1.012336E-07 |
| 12 | -2.620563E-10 | -2.121172E-13 |
| 13 | -3.335456E-08 | 5.148077E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 4.6 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
