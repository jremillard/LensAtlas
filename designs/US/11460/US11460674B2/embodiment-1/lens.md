# Miniature camera lens, 5 elements, 3.54 mm, f/1.65

- lens: US11460674B2/embodiment-1
- source: US11460674B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 1.65
- half_field_deg: 38.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.54 mm at f/1.65, with a half field of 38.95 degrees.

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
- Half field: 38.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.42 | air | stop in the patent, stop |
| 2 | 1.401 | 0.681 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.841 | 0.081 | air | 2 in the patent, asphere |
| 4 | -42.846 | 0.22 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 8.592 | 0.37 | air | 4 in the patent, asphere |
| 6 | -8.365 | 0.289 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -13.282 | 0.401 | air | 6 in the patent, asphere |
| 8 | -10.668 | 0.611 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -1.2 | 0.343 | air | 8 in the patent, asphere |
| 10 | -17.529 | 0.3 | 1.5236 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.178 | 0.374 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.41 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.36497 | -2.8379E-02 | 1.3427E-01 | -5.837E-01 | 1.3371E+00 | -1.7308E+00 | 1.1794E+00 | -3.3603E-01 |
| 3 | -42.31 | -4.772E-02 | 8.292E-02 | -2.9694E-01 | 8.6377E-01 | -1.2444E+00 | 7.9815E-01 | -1.8403E-01 |
| 4 | 90 | -8.8538E-02 | 1.8219E-01 | -1.0639E-01 | 5.9689E-02 | -6.1124E-02 | -2.959E-02 | 6.4136E-02 |
| 5 | 37.872 | -3.3913E-02 | 2.3451E-01 | -6.5602E-01 | 2.3549E+00 | -5.2024E+00 | 5.7643E+00 | -2.5235E+00 |
| 6 | 89.997 | -2.1865E-01 | -2.6155E-02 | -2.286E-01 | 5.8066E-01 | -5.9405E-01 | -3.9307E-01 | 6.7437E-01 |
| 7 | 52.987 | -1.5906E-01 | -1.7553E-01 | 5.6398E-01 | -1.3783E+00 | 2.0121E+00 | -1.6107E+00 | 5.6071E-01 |
| 8 | -71.393 | 1.668E-02 | -1.2803E-01 | 1.7304E-01 | -1.6357E-01 | 1.0013E-01 | -3.7054E-02 | 5.9228E-03 |
| 9 | -0.88974 | 1.845E-01 | -1.9936E-01 | 1.7422E-01 | -5.7103E-02 | -4.4886E-03 | 6.2524E-03 | -9.6687E-04 |
| 10 | 52.918 | -3.1436E-01 | 2.2804E-01 | -8.7357E-02 | 2.1893E-02 | -3.5953E-03 | 3.5042E-04 | -1.5251E-05 |
| 11 | -7.3112 | -1.7397E-01 | 1.2128E-01 | -5.7558E-02 | 1.7327E-02 | -3.2273E-03 | 3.3468E-04 | -1.4517E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.95 deg | 2.95 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
