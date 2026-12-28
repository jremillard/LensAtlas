# Miniature camera lens, 6 elements, 4.356 mm, f/2.2

- lens: US10613298B2/embodiment-2
- source: US10613298B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.356
- f_number: 2.2
- half_field_deg: 41.68
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.356 mm at f/2.2, with a half field of
41.68 degrees.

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
- Half field: 41.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.016 | 0.453 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 7.493 | 0.056 | air | 2 in the patent, asphere |
| 4 | 8.368 | 0.3 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.532 | 0.35 | air | 4 in the patent, asphere |
| 6 | -58.906 | 0.732 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.598 | 0.277 | air | 6 in the patent, asphere |
| 8 | -4.559 | 0.383 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -18.049 | 0.363 | air | 8 in the patent, asphere |
| 10 | 2.721 | 0.593 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -16.978 | 0.689 | air | 10 in the patent, asphere |
| 12 | -1.43 | 0.276 | 1.741 / 52.64 | 11 in the patent, element 6, asphere |
| 13 | -5.91 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.72179 | -2.4329E-03 | -2.9906E-03 | -2.8769E-02 | -5.7392E-03 | -6.126E-03 | 1.1516E-02 | -1.0909E-02 |
| 3 | 5.9769 | -1.3113E-01 | 8.5185E-02 | -4.0356E-02 | -3.256E-02 | 1.4198E-02 | 7.52E-03 | -7.1939E-03 |
| 4 | 35.036 | -1.4588E-01 | 1.9364E-01 | -6.0818E-02 | -2.9803E-02 | 1.9458E-02 | 1.8208E-02 | -1.379E-02 |
| 5 | 5.8278 | -2.9337E-02 | 7.4326E-02 | -2.8696E-02 | 1.9901E-02 | -3.5284E-02 | 4.5335E-02 | -1.6734E-02 |
| 6 | 0 | -6.6543E-02 | -1.2319E-02 | -1.6934E-02 | -1.0999E-02 | 3.4922E-02 | -1.6732E-02 | 1.7462E-02 |
| 7 | -38.074 | -8.3717E-02 | -1.6581E-02 | 1.2936E-02 | 6.6004E-03 | -1.3751E-02 | 9.0856E-03 | -1.0641E-03 |
| 8 | -69.799 | -1.2523E-01 | 7.2408E-02 | -1.3278E-02 | -4.7379E-04 | 2.3239E-03 | -1.295E-03 | 1.1792E-04 |
| 9 | -209.98 | -1.1833E-01 | 5.9504E-02 | -1.452E-03 | -2.1688E-03 | -3.2019E-04 | 1.1657E-04 | 1.2967E-08 |
| 10 | -4.1724 | -6.3252E-02 | 5.2063E-03 | -1.0007E-03 | -9.6328E-04 | 6.4409E-04 | -1.8518E-04 | 1.5536E-05 |
| 11 | 0 | 2.8E-02 | -2.9678E-02 | 9.0821E-03 | -1.5786E-03 | 1.6933E-04 | -1.6568E-05 | 1.1245E-06 |
| 12 | -1.7293 | 2.2064E-02 | -1.57E-02 | 5.8183E-03 | -9.9006E-04 | 8.9662E-05 | -4.2323E-06 | 8.3154E-08 |
| 13 | -12.73 | 5.5996E-03 | -8.2012E-03 | 2.658E-03 | -5.1154E-04 | 5.2714E-05 | -2.6587E-06 | 5.9484E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.356 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.68 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
