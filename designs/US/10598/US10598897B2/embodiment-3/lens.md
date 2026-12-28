# Miniature camera lens, 6 elements, 3.733 mm, f/2.18

- lens: US10598897B2/embodiment-3
- source: US10598897B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.733
- f_number: 2.18
- half_field_deg: 38.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.733 mm at f/2.18, with a half field of
38.45 degrees.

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
- Half field: 38.455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.31 | 0.25 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.273 | 0.03 | air | 2 in the patent, asphere |
| 4 | 0.982 | 0.26 | 1.5445 / 56 | 3 in the patent, element 2, asphere |
| 5 | 2.257 | 0.221 | air | 4 in the patent, asphere |
| 6 | 2.568 | 0.23 | 1.8052 / 25.46 | 5 in the patent, element 3, asphere |
| 7 | 1.635 | 0.121 | air | 6 in the patent, asphere |
| 8 | 5.276 | 0.738 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.882 | 0.739 | air | 8 in the patent, asphere |
| 10 | -1.097 | 0.29 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.552 | 0.139 | air | 10 in the patent, asphere |
| 12 | 2.404 | 1.11 | 1.7738 / 47.17 | 11 in the patent, element 6, asphere |
| 13 | 1.751 | 0.352 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1711 | -2.9123E-02 | 1.3155E-01 | -1.1975E-01 | 1.0256E-01 | -9.8037E-02 | 6.1202E-02 | -7.7245E-04 |
| 3 | -6.218 | -3.4118E-01 | 3.2061E-01 | 1.8404E-01 | -5.9279E-01 | 9.5328E-02 | 5.0287E-01 | -3.0599E-01 |
| 4 | -0.21359 | -4.7592E-01 | 3.1957E-01 | -4.0013E-01 | -1.7854E-01 | 1.6898E-01 | 2.2088E-01 | -2.6531E-01 |
| 5 | 2.2279 | 2.0304E-01 | -3.6708E-01 | -1.8744E-02 | 6.559E-02 | 4.3724E-02 | -4.9358E-02 | -1.5205E-02 |
| 6 | -1.3969 | -2.7548E-01 | 8.5844E-02 | 3.7864E-02 | 1.5926E-02 | -1.4515E-02 | -1.2722E-02 | -7.1178E-03 |
| 7 | -1.1847 | -3.1584E-01 | 1.9922E-01 | -5.8711E-02 | 3.8574E-03 | 3.5955E-03 | 4.9464E-03 | -6.4468E-03 |
| 8 | -16.211 | -2.1232E-02 | -1.0089E-02 | 3.8129E-02 | -1.1853E-02 | -2.9848E-03 | 4.0167E-03 | -1.3227E-03 |
| 9 | -0.59738 | -2.0258E-02 | -3.0832E-03 | 1.1368E-02 | -1.6851E-03 | -5.9337E-04 | 1.5982E-03 | 1.1978E-03 |
| 10 | -5.2036 | -2.678E-02 | 1.5571E-02 | 1.3333E-03 | -3.3987E-04 | 1.14E-04 | 4.1719E-05 | 0 |
| 11 | -1.5018 | 5.3593E-02 | -1.3493E-02 | 4.765E-03 | 8.4256E-04 | -5.5788E-05 | 1.958E-05 | 0 |
| 12 | -19.51 | -9.4236E-02 | 1.9149E-02 | -2.4733E-03 | -9.4341E-04 | 2.7848E-04 | 1.3377E-05 | 0 |
| 13 | -6.443 | -5.041E-02 | 1.4354E-02 | -3.1569E-03 | 3.6975E-04 | -2.0311E-05 | 2.5918E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.733 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.455 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
