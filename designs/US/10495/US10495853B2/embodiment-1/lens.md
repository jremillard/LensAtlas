# Miniature camera lens, 6 elements, 4.217 mm, f/2.2

- lens: US10495853B2/embodiment-1
- source: US10495853B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.217
- f_number: 2.2
- half_field_deg: 42.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Ptd. Ltd. from the patent "Camera Optical Lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.217 mm at f/2.2, with a half field of
42.41 degrees.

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
- Half field: 42.415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 1.946 | 0.5 | 1.5891 / 61.25 | 1 in the patent, element 1, asphere |
| 3 | 26.466 | 0.04 | air | 2 in the patent, asphere |
| 4 | 7.66 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.563 | 0.387 | air | 4 in the patent, asphere |
| 6 | -4.875 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -9.122 | 0.192 | air | 6 in the patent, asphere |
| 8 | 82.332 | 0.592 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -56.338 | 0.41 | air | 8 in the patent, asphere |
| 10 | 10.367 | 0.598 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.956 | 0.829 | air | 10 in the patent, asphere |
| 12 | -2.098 | 0.32 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 7.469 | 0.165 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.6467E-03 | 5.3541E-03 | -1.6664E-02 | 8.5267E-03 | 5.9579E-03 | -6.0779E-03 | 0 |
| 3 | 0 | 3.1078E-02 | -2.8322E-02 | 9.8118E-03 | 7.5866E-03 | 5.861E-03 | -5.1006E-03 | -2.9706E-03 |
| 4 | 22.497 | 8.2462E-03 | -1.8086E-02 | 1.1159E-02 | 1.1947E-02 | 2.8529E-04 | -1.4969E-03 | -2.119E-03 |
| 5 | 0 | -3.1768E-02 | -7.9065E-03 | -9.9911E-03 | -6.4399E-03 | 1.6172E-03 | 3.8761E-03 | 1.9704E-04 |
| 6 | 15.67 | -8.0491E-02 | 2.1485E-02 | 1.1435E-02 | -1.142E-02 | -2.0584E-03 | 4.9905E-03 | 3.7903E-03 |
| 7 | 36.506 | -7.7704E-02 | 7.1507E-02 | 1.3047E-02 | 3.614E-03 | 4.7656E-03 | -8.7867E-03 | 2.4118E-03 |
| 8 | 0 | -1.102E-01 | 4.7173E-02 | -1.4967E-03 | -8.3232E-04 | 5.1943E-04 | -3.7298E-04 | 8.5431E-05 |
| 9 | 0 | -1.0258E-01 | 4.9363E-03 | -2.5994E-03 | 2.3612E-03 | -9.1396E-04 | -5.2916E-05 | 1.5911E-04 |
| 10 | 0 | -3.5542E-02 | 3.2165E-03 | -3.5059E-03 | 7.3204E-04 | -4.0729E-05 | -1.9301E-05 | 5.1153E-06 |
| 11 | -0.46902 | 4.8351E-02 | 3.0695E-03 | -1.8743E-03 | 2.5632E-04 | -5.1902E-06 | -8.9712E-07 | 1.7825E-08 |
| 12 | -5.6583 | -3.422E-02 | 7.047E-03 | 6.1035E-05 | -6.6649E-05 | -5.0601E-06 | 1.4683E-06 | -7.1196E-08 |
| 13 | 3.7026 | -3.1843E-02 | 3.5058E-03 | -2.3169E-04 | 7.9324E-06 | -4.7609E-06 | 8.1238E-07 | -3.7319E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.217 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.415 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
