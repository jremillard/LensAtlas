# Miniature camera lens, 6 elements, 3.878 mm, f/2.1

- lens: US10527820B2/embodiment-2
- source: US10527820B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.878
- f_number: 2.1
- half_field_deg: 38.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.878 mm at f/2.1, with a half field of
38.17 degrees.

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
- Half field: 38.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.7941 | 0.23 | 1.6397 / 23.53 | 1 in the patent, element 1, asphere |
| 3 | 1.051 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.1644 | 0.648 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -36.1168 | 0.399 | air | 4 in the patent, asphere |
| 6 | 3.6317 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.3296 | 0.497 | air | 6 in the patent, asphere |
| 8 | -1.5308 | 0.404 | 1.788 / 47.37 | 7 in the patent, element 4, asphere |
| 9 | -1.6744 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.1247 | 0.695 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -7.0786 | 0.627 | air | 10 in the patent, asphere |
| 12 | -2.6396 | 0.23 | 1.788 / 47.37 | 11 in the patent, element 6, asphere |
| 13 | 5.7418 | 0.139 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.3501 | -1.8442E-02 | 1.8915E-02 | -3.6012E-02 | -1.205E-01 | 2.585E-01 | -2.0549E-01 | 6.196E-02 |
| 3 | -5.6816 | 5.6411E-03 | 3.7711E-02 | -2.4359E-01 | 3.8421E-01 | -3.5538E-01 | 1.6567E-01 | -2.8198E-02 |
| 4 | -6.3471 | 7.5756E-02 | 2.2281E-02 | -1.1438E-01 | 1.6357E-01 | -8.012E-02 | -1.2737E-02 | 1.267E-02 |
| 5 | 87.014 | -7.3632E-02 | 3.2307E-03 | 8.8147E-02 | -2.0275E-01 | 3.1312E-01 | -2.3007E-01 | 5.7262E-02 |
| 6 | 9.4451 | -2.0343E-01 | -7.3394E-02 | 3.7356E-02 | 1.3264E-02 | -8.5417E-03 | 4.0403E-02 | -3.1101E-02 |
| 7 | 4.6051 | -1.2518E-01 | -6.9002E-02 | 3.9489E-02 | 1.8846E-02 | -4.0384E-03 | -1.5255E-02 | 1.2084E-02 |
| 8 | 0.55913 | 1.5496E-01 | -6.8786E-02 | 4.8804E-02 | -6.1618E-05 | -1.3112E-02 | -4.0844E-03 | 8.0208E-03 |
| 9 | -1.3458 | -2.5459E-02 | 2.3992E-02 | -3.2484E-03 | 6.7619E-04 | 4.0963E-04 | 3.6949E-05 | -1.9896E-04 |
| 10 | -25.025 | -1.9835E-02 | 8.8964E-03 | -2.5828E-03 | -3.6681E-04 | 1.6451E-04 | 5.2226E-05 | -1.4725E-05 |
| 11 | 8.0356 | 4.7534E-02 | -2.1724E-02 | 2.4498E-03 | 1.7358E-04 | -1.6065E-04 | -2.2116E-05 | 1.3695E-05 |
| 12 | -12.569 | -3.5535E-02 | 2.2616E-03 | -5.4287E-04 | -3.2347E-04 | -2.4461E-05 | 6.8072E-06 | 5.5411E-06 |
| 13 | 3.5021 | -4.653E-02 | 5.8475E-03 | -1.0736E-03 | 6.4844E-05 | 5.9419E-06 | 3.1572E-07 | -1.4535E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.878 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.175 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
