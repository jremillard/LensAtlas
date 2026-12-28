# Miniature camera lens, 6 elements, 3.565 mm, f/2.1

- lens: US11156804B2/embodiment-1
- source: US11156804B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.565
- f_number: 2.1
- half_field_deg: 39.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.565 mm at f/2.1, with a half field of 39.04 degrees.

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
- Half field: 39.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.459 | 0.22 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.137 | 0.099 | air | 2 in the patent, asphere |
| 4 | 1.861 | 0.235 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 3.068 | 0.032 | air | 4 in the patent, asphere |
| 6 | 2.132 | 0.579 | 1.538 / 74.703 | 5 in the patent, element 3, asphere |
| 7 | -50.11 | 0.617 | air | 6 in the patent, asphere |
| 8 | -9.224 | 0.3 | 1.545 / 55.987 | 7 in the patent, element 4, asphere |
| 9 | -3.153 | 0.368 | air | 8 in the patent, asphere |
| 10 | -0.824 | 0.241 | 1.636 / 23.972 | 9 in the patent, element 5, asphere |
| 11 | -1.028 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.257 | 0.899 | 1.713 / 53.867 | 11 in the patent, element 6, asphere |
| 13 | 1.489 | 0.771 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1158 | -1.268E-01 | 1.8242E-01 | -2.8036E-01 | 2.2979E-01 | 6.8298E-02 | -2.0316E-01 | 8.6813E-02 |
| 3 | -2.0316 | -1.7216E-01 | 2.6347E-01 | -1.4723E-01 | -2.7674E-01 | 2.3663E-01 | 3.4845E-01 | -2.5979E-01 |
| 4 | 1.9577 | -1.0353E-01 | 2.531E-01 | -1.3905E-01 | -5.4321E-01 | 7.231E-02 | 7.9201E-01 | -4.7549E-01 |
| 5 | 0 | 9.9807E-02 | 2.6391E-01 | -4.6561E-01 | 6.5724E-02 | 1.0903E-01 | 0 | 0 |
| 6 | 3.3846 | 1.0159E-02 | -6.2209E-02 | -5.1553E-02 | -9.6318E-02 | 9.3847E-02 | 6.5329E-02 | -1.1754E-01 |
| 7 | 0 | -8.273E-02 | 7.7857E-03 | -1.549E-01 | 1.1325E-01 | -1.6631E-02 | -2.5957E-02 | 0 |
| 8 | 0 | -1.2517E-01 | 1.8103E-03 | -6.7631E-02 | 2.8674E-04 | 1.9848E-02 | -4.9449E-02 | 3.8336E-02 |
| 9 | 5.2816 | -9.7395E-02 | 5.1089E-02 | 1.6339E-02 | -1.8301E-02 | 1.2975E-02 | 1.1769E-02 | -1.0341E-02 |
| 10 | -3.9192 | -9.9624E-02 | 4.5545E-02 | -2.5923E-02 | 1.5736E-02 | 1.1792E-02 | -1.1571E-02 | -3.5945E-04 |
| 11 | -3.4848 | -9.5627E-03 | -3.0467E-02 | 8.6144E-03 | 1.5463E-03 | 7.749E-04 | 5.9042E-04 | 1.708E-04 |
| 12 | -17.857 | -1.0256E-01 | 1.1531E-02 | 6.2006E-04 | 3.8757E-04 | 1.9202E-05 | -2.5367E-05 | 4.7747E-07 |
| 13 | -7.4009 | -4.8782E-02 | 1.0488E-02 | -1.8206E-03 | 1.2298E-04 | 5.9902E-07 | -1.3836E-07 | -3.561E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.565 | mm | 0.0143 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.04 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
