# Miniature camera lens, 6 elements, 3.355 mm, f/2.2

- lens: US10649182B2/embodiment-2
- source: US10649182B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.355
- f_number: 2.2
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.355 mm at f/2.2, with a half field of
41.45 degrees.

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
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop in the patent, stop |
| 2 | 3.448 | 0.202 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.289 | 0.043 | air | 2 in the patent, asphere |
| 4 | 1.695 | 0.241 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 4.683 | 0.027 | air | 4 in the patent, asphere |
| 6 | 1.646 | 0.6 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -209.948 | 0.567 | air | 6 in the patent, asphere |
| 8 | -4.396 | 0.32 | 1.788 / 47.37 | 7 in the patent, element 4, asphere |
| 9 | -2.374 | 0.347 | air | 8 in the patent, asphere |
| 10 | -0.759 | 0.226 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.124 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.463 | 0.933 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.317 | 0.858 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -81.483 | -1.7097E-01 | 2.8324E-01 | -1.9254E-01 | -6.2455E-02 | 1.1742E-01 | 2.5528E-01 | -3.1142E-01 |
| 3 | -8.8424 | -3.2388E-01 | 2.1499E-01 | 1.8867E-01 | -2.6357E-01 | -5.7718E-02 | 9.3302E-02 | -3.6985E-02 |
| 4 | 2.015 | -2.9079E-01 | 4.3544E-02 | -2.9948E-02 | -5.4643E-02 | -1.2863E-01 | -2.4509E-01 | 2.1166E-01 |
| 5 | -101.52 | 1.8375E-01 | 2.0971E-02 | -3.6467E-01 | 8.5309E-02 | 2.446E-01 | -1.7198E-01 | 6.0681E-02 |
| 6 | 1.2478 | -1.3296E-01 | 1.4548E-01 | -2.6034E-01 | 1.769E-02 | 2.3298E-01 | -2.041E-01 | 3.1703E-02 |
| 7 | -119.98 | -7.7105E-02 | -2.7119E-02 | -1.6336E-02 | -4.0815E-02 | 7.1655E-02 | -4.1553E-02 | 1.9249E-03 |
| 8 | -6.8391 | -1.1752E-01 | -3.308E-02 | 3.8503E-04 | -1.7965E-03 | 4.5743E-02 | 4.6712E-02 | -5.1056E-02 |
| 9 | 3.1274 | -8.3456E-02 | 2.3282E-02 | -5.7869E-03 | 3.8732E-03 | 4.7899E-02 | 3.0838E-02 | -3.2472E-02 |
| 10 | -4.6835 | -1.6091E-01 | 1.6962E-02 | -3.4032E-02 | 2.1874E-02 | 3.4559E-02 | -3.1624E-03 | -1.8257E-02 |
| 11 | -5.1347 | -4.8013E-02 | -1.1712E-02 | 1.2356E-02 | 4.1954E-03 | 1.5297E-03 | 8.1124E-04 | -6.0205E-04 |
| 12 | -13.457 | -1.1972E-01 | 2.0945E-02 | 1.7088E-03 | 8.8861E-06 | -8.5235E-05 | -2.425E-05 | 4.6872E-06 |
| 13 | -5.1889 | -5.8696E-02 | 1.5041E-02 | -2.8474E-03 | 2.4728E-04 | 2.0858E-07 | -1.6807E-06 | 8.0208E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.355 | mm | 0.0134 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.45 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
