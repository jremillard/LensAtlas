# Miniature camera lens, 5 elements, 3.61 mm, f/2.21

- lens: US10830998B2/embodiment-1
- source: US10830998B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.21
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
lens and imaging device having the same". It has 5 elements and 9 aspheric surfaces. The focal
length is 3.61 mm at f/2.21, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.895 | 0.64 | 1.5439 / 56 | element 1, asphere |
| 3 | -49.462 | 0.108 | air | asphere |
| 4 | 21.725 | 0.258 | 1.6613 / 20.4 | element 2, asphere |
| 5 | 3.885 | 0.763 | air | asphere |
| 6 | -26.121 | 1 | 1.5439 / 56 | element 3, asphere |
| 7 | -1.573 | 0.239 | air | asphere |
| 8 | 3.156 | 0.308 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 1.569 | 0.588 | air | asphere |
| 10 | infinity | 0.217 | 1.615 / 26 | element 5 |
| 11 | 2.467 | 0.522 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2734 | -2.703E-03 | 1.6518E-02 | -8.7438E-03 | -3.9883E-03 | -2.9941E-03 | -7.0128E-03 | -4.1906E-03 |
| 3 | 0 | -8.2564E-03 | -3.3832E-02 | -2.1369E-02 | -7.2873E-03 | -1.0788E-04 | -1.9141E-03 | -4.7117E-04 |
| 4 | 0 | 7.2144E-03 | -2.8714E-02 | 1.0798E-02 | -1.1613E-03 | 4.9723E-03 | 6.7363E-03 | 6.0194E-03 |
| 5 | 1.1041 | 5.7379E-03 | 2.8334E-02 | 3.0583E-02 | -1.0648E-02 | 2.7861E-03 | 1.1835E-03 | 9.0581E-03 |
| 6 | 0 | 6.0524E-03 | 4.2009E-03 | -2.0887E-02 | 1.777E-03 | 1.5126E-03 | 5.4207E-03 | -4.3961E-04 |
| 7 | -1.8213 | 4.42E-02 | -3.8279E-02 | 4.1828E-05 | 2.454E-03 | 1.151E-03 | 3.47E-04 | 1.7627E-04 |
| 8 | 0 | 8.3929E-02 | -1.9791E-01 | 1.2322E-02 | 1.2867E-02 | 2.5073E-03 | 9.271E-05 | 2.2347E-04 |
| 9 | -3.4831 | 4.7384E-02 | -5.6678E-02 | -1.3698E-02 | 8.7945E-03 | 2.1043E-03 | -6.1634E-05 | -1.8642E-04 |
| 11 | -3.8636 | -1.5863E-02 | -2.893E-02 | 2.9892E-04 | 1.307E-03 | 3.4219E-04 | 4.9726E-05 | 1.7718E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -6.8328E-03 | -2.6115E-03 | -1.9848E-03 | -5.6164E-04 | 1.3485E-03 | 4.9574E-04 | 4.5795E-03 |
| 3 | -2.945E-03 | -1.7939E-03 | 2.6397E-03 | 2.5757E-03 | 1.2631E-03 | 2.1374E-04 | -5.2717E-04 |
| 4 | 4.5625E-03 | 3.2336E-03 | 1.952E-03 | 5.6553E-04 | -9.4054E-04 | -1.0076E-03 | -9.7223E-04 |
| 5 | 3.5266E-03 | 1.854E-03 | 2.1151E-03 | 4.0744E-04 | -1.2658E-03 | -1.2767E-03 | -8.02E-04 |
| 6 | -5.32E-04 | 1.2309E-03 | -6.49E-04 | -8.3074E-04 | 5.0699E-04 | 5.1554E-04 | 2.9463E-04 |
| 7 | -4.4308E-04 | -1.2629E-04 | -7.0594E-05 | -5.1128E-05 | 8.5165E-06 | 3.0044E-05 | 2.1096E-05 |
| 8 | -8.2329E-04 | -2.6595E-04 | 1.0144E-04 | 9.5612E-05 | 2.7707E-05 | 2.4611E-06 | -3.5643E-06 |
| 9 | -7.0919E-05 | -1.9488E-05 | -2.5398E-06 | -7.2025E-07 | 8.7E-07 | 2.5809E-07 | 1.0119E-07 |
| 11 | 4.9784E-06 | -4.5673E-07 | -1.8997E-07 | -1.1589E-07 | -8.8233E-08 | -3.2681E-08 | -8.748E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | -1.3436E-03 | -4.1463E-05 | -1.9035E-04 | 4.1787E-04 |
| 5 | -8.5246E-04 | -2.6099E-04 | -4.4196E-05 | 1.3828E-04 |
| 6 | 8.1066E-05 | -1.4675E-04 | -1.9909E-04 | 9.8622E-05 |
| 7 | 9.2443E-06 | 2.2204E-06 | 4.9581E-07 | -2.7637E-06 |
| 8 | -6.811E-06 | -1.748E-06 | 7.6489E-07 | 3.4152E-07 |
| 9 | 8.3274E-09 | -1.47E-10 | -1.8668E-09 | -7.3234E-10 |
| 11 | -1.8588E-09 | -4.2314E-10 | 2.0506E-10 | 1.8432E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.34088): the printed height is that without distortion.
