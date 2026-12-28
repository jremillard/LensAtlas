# Wide-angle lens, 6 elements, 3.449 mm, f/2.24

- lens: US9804364B2/example-6
- source: US9804364B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.449
- f_number: 2.24
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.449 mm at f/2.24, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.08 | 0.5 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -3.94 | 0.023 | air | asphere |
| 3 | infinity | 0.017 | air | stop |
| 4 | 7.354 | 0.585 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -2.843 | 0.02 | air | asphere |
| 6 | 2.974 | 0.3 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 1.507 | 0.445 | air | asphere |
| 8 | 5.286 | 0.38 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 3.746 | 0.219 | air | asphere |
| 10 | -4.707 | 0.95 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -0.984 | 0.08 | air | asphere |
| 12 | 3.623 | 0.63 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 0.95 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.258E-02 | 1.988E-02 | -2.546E-03 | 0 | 0 | 0 | 0 |
| 2 | 0 | 3.477E-02 | -2.175E-02 | 2.808E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 3.822E-02 | -8.346E-02 | 4.646E-02 | -2.466E-02 | 0 | 0 | 0 |
| 5 | 5.005 | 2.885E-02 | -1.003E-01 | 8.788E-02 | -1.99E-02 | 0 | 0 | 0 |
| 6 | 0 | -8.017E-02 | -2.37E-03 | -2.737E-02 | 6.448E-02 | -2.433E-02 | 0 | 0 |
| 7 | -3.256 | -3.089E-02 | 6.957E-02 | -9.219E-02 | 6.386E-02 | -1.598E-02 | 0 | 0 |
| 8 | 0 | -9.818E-02 | 1.844E-02 | 4.098E-02 | -2.547E-02 | 4.259E-03 | 0 | 0 |
| 9 | 0 | -7.148E-02 | 1.222E-02 | 3.628E-03 | -1.242E-03 | 2.47E-05 | 0 | 0 |
| 10 | 0 | 5.431E-02 | 4.661E-04 | -1.361E-02 | 6.836E-03 | -9.821E-04 | 0 | 0 |
| 11 | -3.537 | -8.332E-02 | 5.415E-02 | -2.359E-02 | 1.027E-02 | -1.633E-03 | -8.706E-05 | 2.771E-05 |
| 12 | 0 | -8.4E-02 | 1.216E-02 | -6.086E-04 | 3.063E-05 | -1.139E-05 | 1.948E-06 | -1.263E-07 |
| 13 | -4.723 | -4.341E-02 | 1.115E-02 | -2.597E-03 | 3.929E-04 | -3.28E-05 | 1.112E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.449 | mm | 0.0138 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.0 deg | 3.47 | mm | 0.0694 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
