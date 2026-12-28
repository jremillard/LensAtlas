# Miniature camera lens, 6 elements, 3.499 mm, f/1.84

- lens: US11378778B2/embodiment-3
- source: US11378778B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.499
- f_number: 1.84
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.499 mm at f/1.84, with a half field
of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.275 | air | stop in the patent, stop |
| 2 | 1.587 | 0.358 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 1.765 | 0.189 | air | 2 in the patent, asphere |
| 4 | 1.75 | 0.265 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.622 | 0.165 | air | 4 in the patent, asphere |
| 6 | -4.258 | 0.442 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -1.1 | 0.06 | air | 6 in the patent, asphere |
| 8 | 4.049 | 0.299 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 1.732 | 0.79 | air | 8 in the patent, asphere |
| 10 | -1.895 | 0.5 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.397 | 0.617 | air | 10 in the patent, asphere |
| 12 | 1.024 | 0.35 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.745 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.254 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.38979 | -8.761E-03 | -1.1459E-01 | 2.331E-01 | 1.3255E-01 | -1.0259E+00 | 1.2258E+00 | -5.0924E-01 |
| 3 | -6.8712 | -3.6637E-02 | 3.0099E-01 | -1.0926E+00 | 1.686E+00 | -8.9207E-01 | -6.3893E-01 | 5.823E-01 |
| 4 | -6.3819 | -1.4273E-01 | -2.1744E-01 | -7.5067E-01 | 2.7268E+00 | -3.0669E+00 | 1.2322E+00 | 0 |
| 5 | -2.6598 | -3.8803E-02 | -1.4919E-01 | -6.4228E-01 | 2.426E+00 | -3.4214E+00 | 1.9864E+00 | -3.3961E-01 |
| 6 | -90 | 1.639E-01 | -7.4996E-02 | 1.2408E+00 | -4.867E+00 | 8.6023E+00 | -7.7707E+00 | 2.736E+00 |
| 7 | -14.799 | -4.5402E-01 | 1.4925E+00 | -3.5349E+00 | 5.374E+00 | -4.0934E+00 | 1.0243E+00 | 1.2938E-01 |
| 8 | 4.005 | 1.3896E-01 | -1.4011E+00 | 3.7126E+00 | -6.2252E+00 | 6.2176E+00 | -3.3893E+00 | 7.6741E-01 |
| 9 | -19.645 | 3.5178E-02 | -3.3503E-01 | 5.5248E-01 | -6.3104E-01 | 4.4004E-01 | -1.7179E-01 | 2.8345E-02 |
| 10 | 0.048065 | 3.1065E-02 | -1.5274E-02 | 4.9949E-02 | -2.5599E-03 | -2.9527E-02 | 1.5881E-02 | -2.4283E-03 |
| 11 | -3.0406 | -1.9573E-01 | 2.4051E-01 | -2.632E-01 | 2.1178E-01 | -9.7218E-02 | 2.3126E-02 | -2.2216E-03 |
| 12 | -6.9587 | -1.1912E-01 | 3.9811E-02 | -5.8373E-03 | -5.6778E-04 | 3.0111E-04 | -3.3188E-05 | 1.1352E-06 |
| 13 | -4.2734 | -7.2243E-02 | 2.4386E-02 | -6.3547E-03 | 1.1369E-03 | -1.4277E-04 | 1.1228E-05 | -3.8133E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.499 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.99848): the printed height may be that of the image sensor,
  or a rounded field angle.
