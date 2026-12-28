# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11340435B2/embodiment-1
- source: US11340435B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.5 mm at f/1.8, with a half field of 41.4 degrees.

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
| 1 | infinity | -0.316 | air | stop in the patent, stop |
| 2 | 1.71 | 0.473 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.784 | 0.066 | air | 2 in the patent, asphere |
| 4 | 2.348 | 0.255 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.092 | 0.356 | air | 4 in the patent, asphere |
| 6 | 26.16 | 0.512 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -50.084 | 0.154 | air | 6 in the patent, asphere |
| 8 | 5.367 | 0.27 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.739 | 0.101 | air | 8 in the patent, asphere |
| 10 | 12.366 | 1.048 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.074 | 0.295 | air | 10 in the patent, asphere |
| 12 | -14.817 | 0.493 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.117 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.152 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.61728 | -5.1971E-03 | 1.8242E-03 | 1.3798E-02 | -2.2711E-02 | 1.6659E-02 | 0 | 0 |
| 3 | -20.605 | -1.867E-01 | 3.9065E-01 | -4.4887E-01 | 3.1429E-01 | -9.7879E-02 | 0 | 0 |
| 4 | 1.656 | -3.2453E-01 | 3.5667E-01 | -2.0265E-01 | -7.8543E-02 | 1.7557E-01 | -8.0732E-02 | 0 |
| 5 | 0.034354 | -1.1889E-01 | 4.8947E-02 | 2.4408E-01 | -5.1468E-01 | 4.3243E-01 | -1.3885E-01 | 0 |
| 6 | 73.267 | -5.2285E-02 | -2.0239E-02 | -7.2382E-02 | 1.1307E-01 | -1.1172E-01 | 0 | 0 |
| 7 | 69.332 | -8.0194E-02 | -1.6616E-01 | 4.4568E-01 | -9.1185E-01 | 1.0012E+00 | -5.8285E-01 | 1.4227E-01 |
| 8 | 7.1627 | -2.3253E-01 | -1.1301E-01 | 3.6472E-01 | -6.0953E-01 | 4.5498E-01 | -1.1475E-01 | 0 |
| 9 | -14.634 | -1.2946E-01 | -7.5131E-03 | 6.3532E-02 | -1.0188E-01 | 7.1787E-02 | -2.0785E-02 | 1.9986E-03 |
| 10 | -90 | -4.1659E-02 | 1.3571E-02 | -2.5521E-02 | 2.2023E-02 | -7.06E-03 | 7.7105E-04 | 0 |
| 11 | -5.0525 | -2.2463E-01 | 2.6486E-01 | -2.5647E-01 | 1.626E-01 | -5.5498E-02 | 9.4686E-03 | -6.4116E-04 |
| 12 | 23.131 | -1.5205E-01 | 6.8315E-02 | -2.364E-02 | 7.9574E-03 | -1.7197E-03 | 1.9139E-04 | -8.4498E-06 |
| 13 | -5.5126 | -7.9119E-02 | 3.7502E-02 | -1.2643E-02 | 2.7103E-03 | -3.5787E-04 | 2.6268E-05 | -8.1035E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
