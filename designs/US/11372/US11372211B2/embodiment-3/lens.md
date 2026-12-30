# Miniature camera lens, 6 elements, 4.232 mm, f/2

- lens: US11372211B2/embodiment-3
- source: US11372211B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.232
- f_number: 2
- half_field_deg: 34.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−−++− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.232 mm at f/2, with a half field of 34.09 degrees.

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
- Half field: 34.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.401 | air | stop in the patent, stop |
| 2 | 10.259 | 0.336 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 50.294 | 0.07 | air | 2 in the patent, asphere |
| 4 | 1.371 | 0.289 | 1.6682 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 1.049 | 0.272 | air | 4 in the patent, asphere |
| 6 | 4.466 | 0.494 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 1.75 | 0.027 | air | 6 in the patent, asphere |
| 8 | 1.49 | 0.29 | 1.6682 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 1.966 | 0.162 | air | 8 in the patent, asphere |
| 10 | 2.858 | 0.556 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -2.153 | 2.199 | air | 10 in the patent, asphere |
| 12 | 20.488 | 0.424 | 1.5142 / 56.26 | 11 in the patent, element 6, asphere |
| 13 | 1.694 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5183 / 64.17 | 13 in the patent |
| 15 | infinity | 0.196 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -615.45 | 2.7373E-01 | -8.6403E-02 | -1.1162E-01 | 2.9105E-01 | -2.7367E-01 | 1.3005E-01 | -2.2845E-02 |
| 3 | -423660 | 3.4251E-01 | 2.2244E-02 | -2.4539E-01 | 4.2203E-01 | -2.7861E-01 | -3.0158E-02 | 1.3474E-01 |
| 4 | -2.7248 | -1.8094E-01 | 4.3239E-01 | -3.9158E-01 | 5.0176E-02 | 1.6619E-01 | -9.0643E-02 | 1.6971E-03 |
| 5 | -4.8373 | -1.4927E-01 | 3.6905E-01 | -7.1041E-01 | 1.5973E+00 | -2.5E+00 | 2.1073E+00 | -7.0673E-01 |
| 6 | 11.722 | -1.1725E-01 | 1.9233E-02 | 2.1346E-01 | -8.1982E-01 | 1.5785E+00 | -1.429E+00 | 4.8505E-01 |
| 7 | -232.13 | -4.2287E-01 | -5.2804E-03 | 1.3811E+00 | -2.7581E+00 | 2.4406E+00 | -1.0588E+00 | 1.9497E-01 |
| 8 | -112.78 | -6.457E-01 | 4.1488E-01 | 8.1055E-02 | 4.1548E-01 | -1.6616E+00 | 1.6431E+00 | -5.1146E-01 |
| 9 | -41.691 | -2.9198E-01 | -4.978E-02 | 6.6427E-01 | -1.0262E+00 | 8.7509E-01 | -4.1645E-01 | 8.6526E-02 |
| 10 | -38.997 | -6.3202E-02 | 1.2007E-03 | -9.9787E-02 | 3.1996E-01 | -2.9776E-01 | 1.2204E-01 | -1.8982E-02 |
| 11 | -2.8215 | -2.2547E-02 | 6.7072E-02 | -1.5173E-01 | 1.6977E-01 | -8.0343E-02 | 1.8173E-02 | -1.5246E-03 |
| 12 | 125.18 | -2.9556E-01 | 1.2357E-01 | -1.1238E-02 | -1.5592E-02 | 5.8553E-03 | -6.0092E-04 | -1.2091E-05 |
| 13 | -7.1883 | -1.7516E-01 | 1.1098E-01 | -4.9618E-02 | 1.4095E-02 | -2.4445E-03 | 2.3553E-04 | -9.6415E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.232 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.09 deg | 2.906 | mm | 0.0581 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 3 of the 4 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5183 is the glass or plastic with 1.51633 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
