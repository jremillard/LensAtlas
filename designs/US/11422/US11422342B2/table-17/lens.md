# Miniature camera lens, 6 elements, 3.401 mm, f/1.8

- lens: US11422342B2/table-17
- source: US11422342B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.401
- f_number: 1.8
- half_field_deg: 42.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+—refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.401 mm at f/1.8, with a half field of 42.18 degrees.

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
- Half field: 42.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29 | air | stop in the patent, stop |
| 2 | 1.545 | 0.537 | 1.5463 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.302 | 0.07 | air | 2 in the patent, asphere |
| 4 | 2.88 | 0.222 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.36 | 0.188 | air | 4 in the patent, asphere |
| 6 | 6.311 | 0.303 | 1.5463 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 19.204 | 0.158 | air | 6 in the patent, asphere |
| 8 | 3.305 | 0.287 | 1.6403 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.659 | 0.163 | air | 8 in the patent, asphere |
| 10 | -7.151 | 0.821 | 1.5463 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.866 | 0.168 | air | 10 in the patent, asphere |
| 12 | -9.115 | 0.42 | 1.537 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.983 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.34 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.40936 | -2.8262E-02 | 6.7159E-02 | -3.4631E-01 | 9.843E-01 | -1.6333E+00 | 1.3772E+00 | -4.744E-01 |
| 3 | -34.724 | -1.2634E-01 | 4.6275E-02 | 6.8349E-01 | -2.5632E+00 | 4.1491E+00 | -3.2513E+00 | 9.5586E-01 |
| 4 | -0.95309 | -3.2513E-01 | 1.4887E-01 | 1.3233E+00 | -4.5584E+00 | 6.9938E+00 | -5.1634E+00 | 1.4066E+00 |
| 5 | -2.3312 | -1.5072E-01 | 1.1339E-01 | 6.4405E-01 | -2.1953E+00 | 3.001E+00 | -1.8736E+00 | 4.0567E-01 |
| 6 | -4.2288 | -2.1232E-02 | -2.5099E-01 | 6.4822E-01 | -1.2497E+00 | 1.0743E+00 | -8.7777E-01 | 6.9492E-01 |
| 7 | 90.004 | -8.1921E-02 | -7.3063E-01 | 3.2637E+00 | -7.7674E+00 | 1.0201E+01 | -7.3115E+00 | 2.3352E+00 |
| 8 | 0.31551 | -3.6381E-01 | -9.4468E-02 | 5.9208E-01 | -8.0817E-01 | 4.1455E-01 | 1.2343E-01 | -1.3501E-01 |
| 9 | -43.045 | 3.5704E-02 | -5.9054E-01 | 1.0846E+00 | -1.2265E+00 | 8.8634E-01 | -3.4631E-01 | 5.3914E-02 |
| 10 | 19.58 | 4.5493E-02 | -4.2599E-02 | -1.6552E-01 | 2.6702E-01 | -1.3999E-01 | 3.0106E-02 | -2.222E-03 |
| 11 | -4.5588 | -2.4452E-01 | 4.059E-01 | -5.2475E-01 | 4.1678E-01 | -1.7369E-01 | 3.5821E-02 | -2.9282E-03 |
| 12 | 22.939 | -1.599E-01 | 7.3793E-02 | -5.8567E-02 | 3.939E-02 | -1.2632E-02 | 1.9003E-03 | -1.0858E-04 |
| 13 | -7.3816 | -1.0675E-01 | 5.3777E-02 | -2.2376E-02 | 5.8797E-03 | -9.0635E-04 | 7.2237E-05 | -2.24E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.401 | mm | 0.0136 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.18 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
