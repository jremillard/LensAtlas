# Miniature camera lens, 6 elements, 3.499 mm, f/1.8

- lens: US11378778B2/embodiment-2
- source: US11378778B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.499
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.499 mm at f/1.8, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop in the patent, stop |
| 2 | 1.725 | 0.495 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | -42.708 | 0.06 | air | 2 in the patent, asphere |
| 4 | 40.41 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 4.996 | 0.334 | air | 4 in the patent, asphere |
| 6 | -4.22 | 0.52 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -2.529 | 0.06 | air | 6 in the patent, asphere |
| 8 | 11.99 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 3.219 | 0.24 | air | 8 in the patent, asphere |
| 10 | -7.985 | 0.965 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.159 | 0.363 | air | 10 in the patent, asphere |
| 12 | 32.803 | 0.497 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.11 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.133 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12811 | 6.8987E-04 | 3.9772E-02 | -3.4828E-02 | 2.2057E-02 | 0 | 0 | 0 |
| 3 | -10 | 1.7797E-01 | -3.3324E-01 | 4.9196E-01 | -4.5499E-01 | 1.8483E-01 | 0 | 0 |
| 4 | 90 | 1.8708E-01 | -4.3224E-01 | 5.7176E-01 | -4.9626E-01 | 2.1315E-01 | 0 | 0 |
| 5 | 11.288 | 5.961E-02 | -3.0096E-01 | 5.0118E-01 | -5.5953E-01 | 2.9117E-01 | 0 | 0 |
| 6 | -1.7783 | -8.9079E-03 | -2.3965E-01 | 3.3015E-01 | -4.0497E-01 | 2.1458E-01 | 0 | 0 |
| 7 | -2.8167 | -7.3841E-02 | -2.8715E-02 | -2.2504E-02 | 2.6873E-02 | 0 | 0 | 0 |
| 8 | 90 | -3.6649E-01 | 3.0454E-01 | -3.313E-01 | 1.6166E-01 | -2.4529E-02 | 0 | 0 |
| 9 | -5.9994 | -3.1894E-01 | 2.7566E-01 | -1.8948E-01 | 7.5713E-02 | -1.4291E-02 | 1.5903E-03 | 0 |
| 10 | 16.438 | -4.9057E-02 | -1.024E-01 | 2.0742E-01 | -1.4233E-01 | 4.8067E-02 | -6.7879E-03 | 0 |
| 11 | -5.5033 | -2.3919E-01 | 2.2252E-01 | -1.6853E-01 | 8.3693E-02 | -1.8741E-02 | 9.6286E-04 | 1.2372E-04 |
| 12 | -90 | -2.3389E-01 | 1.5051E-01 | -6.0543E-02 | 1.4788E-02 | -1.9617E-03 | 1.192E-04 | -1.9073E-06 |
| 13 | -5.8015 | -8.0312E-02 | 3.5703E-02 | -1.0161E-02 | 1.6478E-03 | -1.5071E-04 | 6.3194E-06 | -4.3378E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.499 | mm | 0.014 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
