# Miniature camera lens, 6 elements, 3.525 mm, f/2.2

- lens: US10948694B2/embodiment-3
- source: US10948694B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.525
- f_number: 2.2
- half_field_deg: 39.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.525 mm at f/2.2, with a half field of
39.88 degrees.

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
- Half field: 39.875 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.568 | 0.214 | 1.6613 / 20.37 | 1 in the patent, element 1, asphere |
| 3 | 1.283 | 0.057 | air | 2 in the patent, asphere |
| 4 | 1.66 | 0.503 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 9.995 | 0.151 | air | 4 in the patent, asphere |
| 6 | 2.064 | 0.232 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 2.802 | 0.366 | air | 6 in the patent, asphere |
| 8 | -5.526 | 0.368 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.272 | 0.256 | air | 8 in the patent, asphere |
| 10 | -0.87 | 0.36 | 1.8929 / 20.36 | 9 in the patent, element 5, asphere |
| 11 | -1.25 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.601 | 1.02 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.378 | 0.833 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58713 | -9.5503E-02 | 3.7104E-02 | -1.1193E-01 | -3.0578E-02 | 6.5481E-02 | 2.0336E-01 | -2.2353E-01 |
| 3 | -1.4594 | -1.0455E-01 | 2.1903E-01 | -2.9081E-01 | -2.8885E-01 | 3.838E-01 | 4.7928E-01 | -5.7534E-01 |
| 4 | 1.5406 | -1.2711E-01 | 1.8619E-01 | -2.1957E-01 | -2.2679E-01 | 1.0558E-01 | 3.7737E-01 | -3.3606E-01 |
| 5 | -350 | -1.6629E-01 | 9.7818E-02 | -8.99E-02 | 7.9367E-02 | -5.7485E-02 | -1.7438E-01 | 1.9197E-01 |
| 6 | -3.1452 | -1.8214E-01 | 5.5169E-03 | -6.7243E-02 | 1.3134E-01 | 4.9325E-03 | -2.8238E-01 | 2.6781E-01 |
| 7 | -0.20114 | -7.9559E-02 | -1.157E-01 | -5.611E-04 | 1.2795E-01 | -9.7695E-02 | -1.071E-01 | 1.1641E-01 |
| 8 | 0 | -1.673E-01 | 2.7841E-03 | -6.9015E-02 | -2.2778E-02 | 4.1897E-02 | 2.3644E-02 | -2.7665E-02 |
| 9 | 2.9894 | -1.1697E-01 | 2.0717E-02 | 1.3499E-02 | -1.4746E-02 | 1.3359E-02 | 1.818E-02 | 4.5748E-03 |
| 10 | -4.2069 | -9.1271E-02 | -6.7845E-03 | -2.8371E-02 | 9.1178E-03 | 1.0816E-02 | -8.5369E-03 | -3.0504E-03 |
| 11 | -3.4269 | -7.3021E-03 | -2.6075E-02 | 3.4029E-03 | 1.3317E-03 | 2.759E-04 | 3.533E-04 | 1.8834E-05 |
| 12 | -9.6487 | -1.1781E-01 | 1.9688E-02 | 4.5278E-04 | 1.837E-06 | -6.0158E-05 | -2.263E-05 | 5.9733E-06 |
| 13 | -5.0815 | -4.9401E-02 | 1.0718E-02 | -1.7452E-03 | 1.1211E-04 | -1.1899E-06 | -3.5817E-07 | 1.5188E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.525 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.875 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
