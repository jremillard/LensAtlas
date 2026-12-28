# Miniature camera lens, 6 elements, 3.894 mm, f/1.8

- lens: US10379320B2/embodiment-3
- source: US10379320B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.894
- f_number: 1.8
- half_field_deg: 42.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.894 mm at f/1.8, with a half field of
42.05 degrees.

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
- Half field: 42.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.226 | air | stop in the patent, stop |
| 2 | 2.187 | 0.785 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.019 | 0.076 | air | 2 in the patent, asphere |
| 4 | 7.109 | 0.469 | 2.099763 / 34.63 | 3 in the patent, element 2, asphere |
| 5 | 11.787 | 0.065 | air | 4 in the patent, asphere |
| 6 | -14.398 | 0.229 | 1.615 / 25.3 | 5 in the patent, element 3, asphere |
| 7 | -2.74 | 0.089 | air | 6 in the patent, asphere |
| 8 | -1.873 | 0.238 | 2.145693 / 20.48 | 7 in the patent, element 4, asphere |
| 9 | -3.989 | 0.177 | air | 8 in the patent, asphere |
| 10 | 4.755 | 0.815 | 1.544 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | -2.092 | 0.745 | air | 10 in the patent, asphere |
| 12 | -3.206 | 0.633 | 1.526 / 53.1 | 11 in the patent, element 6, asphere |
| 13 | 2.613534 | 0.428 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.2930182 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0768 | -2.4656867E-02 | -4.404011E-03 | 2.77744E-04 | -2.1293586E-02 | 2.831539E-02 | -1.7834953E-02 | 2.650198E-03 |
| 3 | 12.568 | -1.9620671E-01 | 6.3430725E-02 | -3.0150638E-02 | 1.1674731E-02 | -4.58666E-04 | -2.679094E-03 | -1.763337E-03 |
| 4 | 19.335 | -1.7697894E-01 | 2.9483128E-02 | 1.4275015E-02 | -2.3020081E-02 | 1.0907287E-02 | -9.938197E-03 | 3.32474E-03 |
| 5 | -1212.5 | -7.9490071E-02 | -1.6582388E-01 | 1.6123655E-01 | -5.3549616E-02 | 3.615599E-03 | -3.70611E-04 | 5.72788E-04 |
| 6 | -26.817 | -4.0509726E-02 | -1.8045863E-01 | 1.3263959E-01 | 1.902717E-03 | -1.0223045E-02 | -3.166603E-03 | 1.390317E-03 |
| 7 | -5.7204 | -5.886658E-03 | -7.6509565E-02 | 8.2072042E-02 | -1.8033057E-02 | 2.95648E-03 | -1.922482E-03 | 3.66031E-04 |
| 8 | -0.24191 | -9.619914E-03 | 5.5541446E-02 | 2.8696834E-02 | -1.3545835E-02 | -5.406218E-03 | 2.388419E-03 | 3.50908E-05 |
| 9 | -10.8 | -6.1247308E-02 | 9.7380309E-02 | -1.6989563E-02 | -1.470847E-03 | 9.37559E-04 | -9.06529E-05 | -4.31E-06 |
| 10 | 5.7488 | -4.6604588E-02 | 2.2033671E-02 | -1.9362352E-02 | 6.813071E-03 | -1.034528E-03 | -3.74E-05 | 3.72E-05 |
| 11 | -0.020969 | 1.0668875E-01 | -3.3979968E-02 | 2.379597E-03 | 7.45338E-04 | -2.53836E-04 | 1.85358E-05 | 2.63E-05 |
| 12 | 0.13926 | 1.0668875E-01 | -5.1906214E-02 | 2.3689795E-02 | -7.43884E-03 | 9.57087E-04 | 1.56589E-04 | -3.39E-05 |
| 13 | -1.0734 | 2.1473749E-02 | 6.968629E-03 | -3.88026E-04 | -4.98E-05 | 1.09E-05 | -7.83E-07 | 2.03E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.894 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.05 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
