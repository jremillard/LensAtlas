# Miniature camera lens, 6 elements, 3.868 mm, f/2.1

- lens: US10527820B2/embodiment-3
- source: US10527820B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.868
- f_number: 2.1
- half_field_deg: 38.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.868 mm at f/2.1, with a half field of
38.17 degrees.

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
- Half field: 38.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.478 | 0.23 | 1.6397 / 23.53 | 1 in the patent, element 1, asphere |
| 3 | 1.491 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.5018 | 0.65 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -9.6667 | 0.54 | air | 4 in the patent, asphere |
| 6 | 9.4127 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 4.8544 | 0.393 | air | 6 in the patent, asphere |
| 8 | -1.7207 | 0.502 | 1.816 / 46.62 | 7 in the patent, element 4, asphere |
| 9 | -2.5044 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.7919 | 0.882 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -4.9854 | 0.7 | air | 10 in the patent, asphere |
| 12 | -2.1007 | 0.23 | 1.883 / 40.95 | 11 in the patent, element 6, asphere |
| 13 | 15.2758 | 0.098 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.267 | -4.23E-02 | 1.1534E-02 | -2.9806E-02 | -1.1377E-01 | 2.5954E-01 | -2.0832E-01 | 6.1157E-02 |
| 3 | -9.1938 | -1.2561E-02 | 2.9788E-02 | -2.4053E-01 | 3.9314E-01 | -3.4672E-01 | 1.6792E-01 | -3.5702E-02 |
| 4 | -8.6203 | 7.2309E-02 | 2.5071E-02 | -1.1386E-01 | 1.6224E-01 | -7.9769E-02 | -9.6157E-03 | 1.6018E-02 |
| 5 | -50.161 | -5.9387E-02 | 1.5626E-02 | 8.1821E-02 | -2.1492E-01 | 3.0971E-01 | -2.2415E-01 | 6.5863E-02 |
| 6 | 12.087 | -2.4604E-01 | -6.2316E-02 | 8.2624E-02 | 1.6304E-02 | -4.3519E-02 | 2.6756E-02 | -4.1053E-03 |
| 7 | -23.539 | -1.5106E-01 | -4.1941E-02 | 3.8283E-02 | 2.1107E-02 | -3.17E-03 | -2.0113E-02 | 9.7288E-03 |
| 8 | 0.58815 | 1.6877E-01 | -1.5691E-01 | 5.7074E-02 | 1.3792E-02 | -6.1449E-03 | -4.9875E-03 | 2.2696E-03 |
| 9 | 0.20657 | -6.8202E-02 | 2.0672E-02 | -6.0535E-03 | 5.6593E-04 | 5.4851E-04 | 2.8478E-04 | -1.0142E-04 |
| 10 | -9.0403 | -2.4266E-02 | 8.3066E-03 | -2.4494E-03 | -4.1765E-04 | 1.3262E-04 | 4.9175E-05 | -1.1151E-05 |
| 11 | 4.5734 | 6.6743E-02 | -2.6698E-02 | 3.1698E-03 | 3.1145E-04 | -1.5437E-04 | -2.5996E-05 | 1.1451E-05 |
| 12 | -1.8606 | -2.3404E-02 | 5.5842E-03 | -2.7785E-04 | -3.1063E-04 | -2.8329E-05 | 3.4326E-06 | 3.4965E-06 |
| 13 | 10.541 | -4.1576E-02 | 8.2124E-03 | -9.7175E-04 | 4.0931E-05 | 4.8123E-07 | 1.4028E-07 | -1.6065E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.868 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.17 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
