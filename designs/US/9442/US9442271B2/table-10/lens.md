# Miniature camera lens, 5 elements, 4.9475 mm

- lens: US9442271B2/table-10
- source: US9442271B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9475
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens unit".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.9475 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.649 | 0.692 | 1.534 / 56.200 | element 1, asphere |
| 2 | -17.857 | 0.05 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | -33.464 | 0.4 | 1.614 / 25.600 | element 2, asphere |
| 5 | 3.069 | 0.66 | air | asphere |
| 6 | 5.521 | 0.435 | 1.534 / 56.200 | element 3, asphere |
| 7 | 7.247 | 0.324 | air | asphere |
| 8 | -2.864 | 0.838 | 1.614 / 25.600 | element 4, asphere |
| 9 | -3.554 | 0.05 | air | asphere |
| 10 | 2.093 | 0.891 | 1.534 / 56.200 | element 5, asphere |
| 11 | 1.634 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 13 | infinity | 0.709 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.73137 | 2.1043E-02 | -2.1087E-03 | 1.4879E-02 | -1.364E-02 | 0 | 0 |
| 2 | 63.414 | -9.2536E-03 | 4.0018E-02 | -5.2746E-02 | 1.1953E-02 | 0 | 0 |
| 4 | 0 | -2.5029E-02 | 8.3666E-02 | -9.5937E-02 | 4.0994E-02 | 0 | 0 |
| 5 | 6.3117 | -3.3108E-02 | 6.4702E-02 | -6.4244E-02 | 3.3962E-02 | 0 | 0 |
| 6 | 0 | -6.7692E-02 | 6.4702E-02 | 5.5436E-02 | -2.7922E-02 | 0 | 0 |
| 7 | 0 | 2.9193E-02 | -1.247E-01 | 7.7632E-02 | -1.8549E-02 | 0 | 0 |
| 8 | -33.044 | 5.9958E-02 | -4.7098E-02 | -3.3764E-02 | 3.5789E-02 | -8.7537E-03 | 0 |
| 9 | -24.258 | 4.0732E-02 | -3.4555E-02 | 8.3201E-03 | -6.6003E-04 | -1.1978E-05 | 0 |
| 10 | -4.493 | -6.1268E-02 | 1.7272E-02 | -3.9021E-03 | 5.2804E-04 | -2.8354E-05 | 0 |
| 11 | -6.2953 | -3.0681E-02 | 5.4197E-03 | -9.2536E-04 | 5.893E-05 | -8.3315E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9475 | mm | 0.0198 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11.
- Unclear: off the axis the rays do not meet although the values agree with the text of the patent.
  At least two aspheric terms must be misprinted; it is not settled which. A6 of surface 6 (S5) is
  the same number as A6 of surface 5 (S4) in the table and probably copied. The page image is
  needed.
