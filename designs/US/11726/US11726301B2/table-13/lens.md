# Miniature camera lens, 6 elements, 3.8 mm, f/2.3

- lens: US11726301B2/table-13
- source: US11726301B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.3
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and
electronic device including the same". It has 6 elements and 12 aspheric surfaces. The focal length
is -3.80928 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01 in front of surface 1.
- F-number 2.3 (focal length divided by entrance pupil diameter).
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.336561 | 0.544296 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 7.603372 | 0.120526 | air | asphere |
| 3 | -485.973 | 0.313817 | 1.6737 / 19.25 | element 2, asphere |
| 4 | 5.502457 | 0.361361 | air | asphere |
| 5 | 19.58728 | 0.22 | 1.59294 / 31.10 | element 3, asphere |
| 6 | 19.05897 | 0.146213 | air | asphere |
| 7 | 7.714621 | 0.22 | 1.66917 / 19.70 | element 4, asphere |
| 8 | 6.033614 | 0.32176 | air | asphere |
| 9 | 16.48896 | 0.314722 | 1.59572 / 28.70 | element 5, asphere |
| 10 | -3.65652 | 0.510038 | air | asphere |
| 11 | 19.39117 | 0.337765 | 1.57913 / 33.90 | element 6, asphere |
| 12 | 1.38632 | 0.163917 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.20 | filter or cover glass |
| 14 | infinity | 0.461456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.275786 | -0.03012 | -0.05064 | 0.100984 | -0.64169 | 2.079722 | -5.46804 | 9.383538 | -9.04894 | 3.572005 |
| 2 | -128.797 | -0.07671 | 0.095016 | -1.64779 | 11.31482 | -45.0208 | 108.6562 | -156.36 | 122.7601 | -40.4083 |
| 3 | 308411.9 | -0.0593 | 0.201743 | -0.77579 | 5.833689 | -24.0941 | 60.25096 | -90.4071 | 74.63873 | -26.0263 |
| 4 | 16.10365 | 0.027754 | 0.230328 | -1.15763 | 11.32151 | -57.9712 | 175.841 | -312.77 | 302.1114 | -121.939 |
| 5 | 0 | -0.14943 | 0.329266 | -3.22588 | 16.10163 | -52.209 | 108.9093 | -140.519 | 101.2685 | -30.6638 |
| 6 | -223.237 | -0.21448 | 0.547116 | -3.00292 | 9.628789 | -21.5841 | 31.36806 | -27.7478 | 13.02908 | -2.20486 |
| 7 | -16.9935 | -0.36296 | 0.523631 | -1.06775 | 2.205786 | -5.40201 | 9.962776 | -11.63 | 7.579889 | -2.05963 |
| 8 | 0 | -0.33197 | 0.19182 | 0.212233 | -1.2082 | 2.251611 | -2.43684 | 1.615869 | -0.59089 | 0.089055 |
| 9 | 0 | 0.025831 | -0.44791 | 1.194608 | -2.28378 | 2.816209 | -2.32788 | 1.211492 | -0.34583 | 0.040595 |
| 10 | -1.44658 | 0.091009 | -0.25576 | 0.580848 | -0.78058 | 0.572669 | -0.23928 | 0.057145 | -0.00725 | 3.78E-04 |
| 11 | -12.6817 | -0.60506 | 0.639085 | -0.39897 | 0.16435 | -0.04521 | 0.008203 | -0.00094 | 6.23E-05 | -1.81E-06 |
| 12 | -11.6076 | -0.27909 | 0.254791 | -0.15675 | 0.064452 | -0.01813 | 0.003458 | -4.30E-04 | 3.15E-05 | -1.03E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0158 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
