# Miniature camera lens, 6 elements, 3.702 mm, f/2.2

- lens: US11333851B2/embodiment-2
- source: US11333851B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.702
- f_number: 2.2
- half_field_deg: 41.11
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.702 mm at f/2.2, with a half field of
41.11 degrees.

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
- Half field: 41.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 2.172 | 0.269 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.363 | 0.039 | air | 2 in the patent, asphere |
| 4 | 3.005 | 0.538 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.16 | 0.035 | air | 4 in the patent, asphere |
| 6 | -16.551 | 0.534 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.855 | 0.261 | air | 6 in the patent, asphere |
| 8 | 18.257 | 0.319 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -177.406 | 0.4 | air | 8 in the patent, asphere |
| 10 | -4.453 | 0.558 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.063 | 0.303 | air | 10 in the patent, asphere |
| 12 | 13.596 | 0.551 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.148 | 0.902 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29595 | -4.4237E-02 | -1.8238E-01 | 5.0954E-01 | -3.3402E-01 | -1.7374E+00 | 3.362E+00 | -1.7896E+00 |
| 3 | -2.3916 | -8.9507E-02 | -3.9193E-03 | -3.7303E-02 | -6.5462E-02 | 3.97E-02 | 1.228E-01 | -1.436E-01 |
| 4 | 0.65576 | -4.0432E-02 | 5.16E-02 | -6.6446E-02 | 1.2666E-01 | 3.4392E-02 | -1.4768E-01 | 4.9843E-02 |
| 5 | 0.53972 | 9.5445E-03 | -3.1415E-02 | -8.4062E-03 | 3.366E-02 | 4.8724E-02 | -3.5611E-02 | 0 |
| 6 | 0 | -6.1656E-02 | -6.3937E-02 | 1.9377E-02 | -4.0547E-02 | 1.4116E-03 | 2.6877E-02 | 0 |
| 7 | -10.231 | 4.249E-03 | -7.0133E-03 | -5.7388E-03 | -5.3891E-04 | 8.1656E-04 | -6.963E-04 | -1.2487E-03 |
| 8 | 0 | -8.0107E-02 | 2.2643E-02 | 1.4309E-02 | 6.728E-04 | -1.7657E-03 | -2.251E-03 | 2.5874E-04 |
| 9 | 0 | -9.7073E-02 | 3.7348E-03 | -8.467E-04 | 5.752E-03 | 8.5784E-05 | 4.6735E-04 | 1.0205E-03 |
| 10 | 7.1578 | -2.3071E-02 | -8.1258E-03 | 5.2623E-03 | -4.7379E-03 | 1.4718E-03 | -6.3135E-05 | 1.7137E-04 |
| 11 | -3.1433 | -5.6849E-02 | 1.8494E-02 | 5.4439E-03 | -1.3747E-03 | 6.5267E-05 | -1.1448E-05 | -8.5797E-06 |
| 12 | 0 | -5.5593E-02 | 1.2741E-02 | -1.2842E-03 | 8.0483E-05 | -3.1003E-06 | -1.9883E-07 | 2.4943E-08 |
| 13 | -5.5194 | -3.6819E-02 | 7.8559E-03 | -1.2461E-03 | 9.6978E-05 | -1.3488E-06 | -3.9948E-07 | 2.4608E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.702 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.11 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
