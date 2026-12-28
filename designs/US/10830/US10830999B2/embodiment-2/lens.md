# Miniature camera lens, 6 elements, 3.552 mm, f/2

- lens: US10830999B2/embodiment-2
- source: US10830999B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.552
- f_number: 2
- half_field_deg: 39.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.552 mm at f/2, with a half field of
39.65 degrees.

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
- Half field: 39.645 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.638 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.23 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.505 | 0.513 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 7.573 | 0.16 | air | 4 in the patent, asphere |
| 6 | 1.853 | 0.247 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 2.57 | 0.367 | air | 6 in the patent, asphere |
| 8 | -5.352 | 0.37 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.297 | 0.389 | air | 8 in the patent, asphere |
| 10 | -1.027 | 0.324 | 1.808 / 22.761 | 9 in the patent, element 5, asphere |
| 11 | -1.239 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.812 | 0.962 | 1.8 / 42.241 | 11 in the patent, element 6, asphere |
| 13 | 1.608 | 0.765 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.99756 | -1.1033E-01 | 5.4919E-02 | -7.9131E-02 | -3.1721E-02 | 4.0048E-02 | 1.1727E-01 | -1.0548E-01 |
| 3 | -2.0607 | -1.2488E-01 | 2.1319E-01 | -2.545E-01 | -2.4864E-01 | 3.4116E-01 | 4.0761E-01 | -4.3919E-01 |
| 4 | 0.88296 | -1.6464E-01 | 1.9246E-01 | -2.2233E-01 | -2.0356E-01 | 1.5873E-01 | 4.1523E-01 | -3.2579E-01 |
| 5 | -167.17 | -1.541E-01 | 1.1917E-01 | -7.2086E-02 | 4.2162E-02 | -3.0983E-02 | -1.0295E-01 | 1.7409E-01 |
| 6 | -2.8276 | -1.8258E-01 | 1.2137E-02 | -9.7562E-02 | 1.6082E-01 | 3.0722E-02 | -2.6458E-01 | 2.0471E-01 |
| 7 | -0.18385 | -8.6009E-02 | -1.3389E-01 | -1.16E-02 | 1.5706E-01 | -1.0163E-01 | -9.5849E-02 | 9.3618E-02 |
| 8 | 0 | -1.2052E-01 | -1.8895E-02 | -8.4845E-02 | -2.8886E-02 | 3.9472E-02 | 3.9442E-02 | -1.0322E-02 |
| 9 | 3.0879 | -9.055E-02 | 1.447E-02 | 3.4935E-03 | -2.3427E-02 | 8.7528E-03 | 2.1381E-02 | 1.3E-02 |
| 10 | -4.5167 | -6.8858E-02 | -1.635E-02 | -1.9231E-02 | 1.0405E-02 | 1.0794E-02 | -7.8229E-03 | -1.6447E-03 |
| 11 | -3.6434 | -7.5075E-03 | -2.2172E-02 | 5.6992E-03 | 2.4448E-03 | 4.4755E-04 | 2.4277E-04 | -2.3639E-04 |
| 12 | -20.981 | -1.108E-01 | 1.9559E-02 | 4.9873E-04 | 3.577E-05 | -4.3537E-05 | -2.4189E-05 | 4.2056E-06 |
| 13 | -8.9562 | -4.8083E-02 | 1.0083E-02 | -1.7159E-03 | 1.2379E-04 | -7.8441E-07 | -3.2965E-07 | 1.0706E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.552 | mm | 0.0142 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.645 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
