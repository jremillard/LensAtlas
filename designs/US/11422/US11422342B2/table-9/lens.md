# Miniature camera lens, 6 elements, 3.349 mm, f/1.8

- lens: US11422342B2/table-9
- source: US11422342B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.349
- f_number: 1.8
- half_field_deg: 42.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+—refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.349 mm at f/1.8, with a half field of 42.55 degrees.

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
- Half field: 42.545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop in the patent, stop |
| 2 | 1.604 | 0.525 | 1.5463 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 4.037 | 0.086 | air | 2 in the patent, asphere |
| 4 | 2.824 | 0.222 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.043 | 0.197 | air | 4 in the patent, asphere |
| 6 | 6.485 | 0.322 | 1.5463 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 136.328 | 0.149 | air | 6 in the patent, asphere |
| 8 | 2.718 | 0.225 | 1.6403 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.604 | 0.199 | air | 8 in the patent, asphere |
| 10 | -5.24 | 0.792 | 1.5463 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.943 | 0.234 | air | 10 in the patent, asphere |
| 12 | -23.16 | 0.397 | 1.537 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.983 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.275 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.50799 | -1.7245E-02 | 5.1881E-02 | -3.3055E-01 | 9.9625E-01 | -1.6317E+00 | 1.3727E+00 | -4.7091E-01 |
| 3 | -37.533 | -1.0516E-01 | 6.1872E-02 | 7.0481E-01 | -2.5726E+00 | 4.0279E+00 | -3.0255E+00 | 8.0572E-01 |
| 4 | 0.41118 | -3.1603E-01 | 1.1516E-01 | 1.3403E+00 | -4.5474E+00 | 6.7942E+00 | -4.8974E+00 | 1.2458E+00 |
| 5 | -3.0344 | -1.6174E-01 | 1.0731E-01 | 6.4231E-01 | -2.151E+00 | 2.8657E+00 | -1.9189E+00 | 5.3454E-01 |
| 6 | -9.4247 | -1.9977E-02 | -2.1156E-01 | 6.1098E-01 | -1.2361E+00 | 1.3002E+00 | -1.2849E+00 | 8.6539E-01 |
| 7 | -89.984 | -7.815E-02 | -7.2275E-01 | 3.2075E+00 | -7.6423E+00 | 1.0109E+01 | -7.349E+00 | 2.3778E+00 |
| 8 | 1.0361 | -3.5468E-01 | -1.3017E-01 | 6.1498E-01 | -8.3757E-01 | 4.3205E-01 | 1.0337E-01 | -1.1554E-01 |
| 9 | -38.468 | 2.7971E-02 | -5.9828E-01 | 1.0939E+00 | -1.2373E+00 | 8.9839E-01 | -3.5086E-01 | 5.4279E-02 |
| 10 | 11.171 | 5.0544E-02 | -3.9454E-02 | -1.6666E-01 | 2.6243E-01 | -1.3678E-01 | 3.0542E-02 | -2.615E-03 |
| 11 | -5.2891 | -2.3861E-01 | 4.0836E-01 | -5.2776E-01 | 4.1626E-01 | -1.7317E-01 | 3.5713E-02 | -2.909E-03 |
| 12 | 90.692 | -1.7392E-01 | 7.931E-02 | -5.9433E-02 | 3.9236E-02 | -1.2618E-02 | 1.9047E-03 | -1.1039E-04 |
| 13 | -6.7109 | -1.0764E-01 | 5.4492E-02 | -2.266E-02 | 5.9241E-03 | -9.0669E-04 | 7.1931E-05 | -2.1513E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.349 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.545 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00009 or the text next to it |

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
