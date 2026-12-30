# Wide-angle lens, 7 elements, 2.14 mm, f/2.4

- lens: US11567295B2/table-9
- source: US11567295B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.4
- half_field_deg: 77.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 2.14 mm at f/2.4, with a
half field of 77.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 77.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.8194 | 1 | 1.78 / 49.61 | element 1 |
| 2 | 2.1919 | 1.4785 | air |  |
| 3 | 26.2850 | 1.3 | 1.67 / 20.37 | element 2, asphere |
| 4 | -11.5564 | 0.2791 | air | asphere |
| 5 | -8.4738 | 1.7333 | 1.55 / 56.11 | element 3, asphere |
| 6 | -2.1087 | 0.03 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 6.1365 | 2.0205 | 1.76 / 52.33 | element 4 |
| 9 | -4.8646 | 0.03 | air |  |
| 10 | -3.8048 | 0.5 | 1.67 / 20.37 | element 5, asphere |
| 11 | 6.3870 | 0.0839 | air | asphere |
| 12 | 3.2879 | 0.6877 | 1.55 / 56.11 | element 6, asphere |
| 13 | 13.2663 | 0.8971 | air | asphere |
| 14 | 10.0433 | 0.5 | 1.55 / 56.11 | element 7, asphere |
| 15 | 5.1766 | 0.3065 | air | asphere |
| 16 | infinity | 0.21 | 1.53 / 55.77 | filter or cover glass |
| 17 | infinity | 0.3126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 17.9043 | 1.6324E-02 | -5.7902E-03 | 2.9506E-03 | -1.4449E-03 | 4.5295E-04 | -8.1463E-05 | 6.2071E-06 |
| 4 | -45.7131 | 6.1771E-02 | -2.9788E-02 | 3.9813E-02 | -4.6294E-02 | 3.7996E-02 | -1.6504E-02 | 2.972E-03 |
| 5 | -25.3415 | 3.109E-02 | -2.3458E-02 | -1.8045E-02 | 5.4094E-02 | -4.9601E-02 | 2.0867E-02 | -3.4798E-03 |
| 6 | -0.4395 | 3.2283E-03 | -7.4923E-03 | 3.9417E-03 | 3.7418E-04 | -3.5406E-03 | 2.3105E-03 | -4.7177E-04 |
| 10 | -23.4196 | 4.0675E-02 | -7.6121E-02 | 1.0345E-01 | -9.8284E-02 | 5.6092E-02 | -1.7191E-02 | 2.1331E-03 |
| 11 | -3.6797 | 8.1032E-02 | -1.0332E-01 | 1.0015E-01 | -6.4718E-02 | 2.5348E-02 | -5.417E-03 | 4.7367E-04 |
| 12 | -7.1228 | -1.564E-02 | -4.2164E-03 | 2.2308E-02 | -1.8994E-02 | 8.4131E-03 | -2.0678E-03 | 2.1097E-04 |
| 13 | 4.4515 | -4.8204E-02 | 1.5088E-02 | 1.0468E-02 | -1.1887E-02 | 5.8522E-03 | -1.4783E-03 | 1.4643E-04 |
| 14 | 27.1663 | -5.7921E-02 | -7.3242E-02 | 1.4825E-02 | 2.3688E-02 | -1.6383E-02 | 4.2248E-03 | -3.9999E-04 |
| 15 | -3.1277 | 4.7323E-02 | -1.115E-01 | 6.0008E-02 | -1.813E-02 | 3.1977E-03 | -3.0879E-04 | 1.2737E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.0257 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.53 / 55.77, 1.546 for 1.55 /
  56.11, 1.669 for 1.67 / 20.37 the focal length is 2.138 mm and the rays meet; with the printed
  ones it is 2.12 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
