# Miniature camera lens, 4 elements, 3.254 mm, f/2.39

- lens: US8730594B2/table-5
- source: US8730594B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.254
- f_number: 2.39
- half_field_deg: 34.71
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 3.254 mm at
f/2.39, with a half field of 34.71 degrees.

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
- Half field: 34.7062 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.390283 | 0.6 | 1.534622 / 56.1603 | element 1, stop, asphere |
| 2 | -3.361771 | 0.05 | air | asphere |
| 3 | -3.406991 | 0.3 | 1.61422 / 25.5765 | element 2, asphere |
| 4 | 4.860116 | 0.571 | air | asphere |
| 5 | -2.042695 | 0.604 | 1.544135 / 55.9763 | element 3, asphere |
| 6 | -0.741764 | 0.097 | air | asphere |
| 7 | -66.6666 | 0.4 | 1.534622 / 56.1603 | element 4, asphere |
| 8 | 0.930527 | 0.3 | air | asphere |
| 9 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 10 | infinity | 0.6928044 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.1934E-02 | -1.7794E-02 | -2.07293E-01 | 7.361262E-01 | -1.940794E+00 | 1.8001707E+00 | -8.66923E-01 |
| 2 | 0 | 2.33877E-01 | -7.53654E-01 | 1.487462E-01 | 6.166109E-01 | 8.83973E-02 | -7.58143E-01 | 0 |
| 3 | 0 | 4.017497E-01 | -9.9147E-01 | 7.11202E-02 | 3.7375529E+00 | -8.711756E+00 | 1.1057563E+01 | -5.775434E+00 |
| 4 | 0 | 2.310361E-01 | -1.14023E-01 | -1.259055E+00 | 5.0729995E+00 | -7.881817E+00 | 4.9578771E+00 | 0 |
| 5 | 0 | -3.139E-03 | -6.9247E-02 | -2.29727E-01 | 5.004715E-01 | 5.455783E-01 | -2.420227E+00 | 1.7866983E+00 |
| 6 | -0.600242 | 6.993895E-01 | -1.18383E+00 | 1.7198708E+00 | -1.264343E+00 | 4.41837E-01 | 0 | 0 |
| 7 | 0 | -1.54228E-01 | -7.8433E-02 | 2.502051E-01 | -2.11705E-01 | 8.01314E-02 | -1.1232E-02 | 0 |
| 8 | -7.420764 | -2.15513E-01 | 2.163473E-01 | -2.03441E-01 | 1.300665E-01 | -5.224E-02 | 1.15871E-02 | -1.089E-03 |
| 10 | -0.753654 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.254 | mm | 0.013 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
