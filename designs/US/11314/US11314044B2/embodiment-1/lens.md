# Miniature camera lens, 6 elements, 3.238 mm, f/2.04

- lens: US11314044B2/embodiment-1
- source: US11314044B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.238
- f_number: 2.04
- half_field_deg: 44.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.238 mm at f/2.04, with a half field
of 44.97 degrees.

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
- Half field: 44.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 4.346 | 0.294 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 18.578 | 0.043 | air | 2 in the patent, asphere |
| 4 | 2.525 | 0.497 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -83.019 | 0.164 | air | 4 in the patent, asphere |
| 6 | 23.832 | 0.212 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 4.762 | 0.323 | air | 6 in the patent, asphere |
| 8 | -3.272 | 0.398 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.93 | 0.127 | air | 8 in the patent, asphere |
| 10 | -0.796 | 0.297 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.157 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.046 | 0.891 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.069 | 1.015 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.962 | -1.4115E-01 | -8.2262E-02 | 7.1533E-02 | 1.9623E-01 | -8.8715E-01 | 1.3831E+00 | -7.4679E-01 |
| 3 | -107.54 | -2.994E-01 | 2.5733E-01 | -1.784E-01 | -3.2474E-02 | 3.4518E-01 | -4.8556E-01 | 2.5679E-01 |
| 4 | -11.419 | -3.364E-03 | 1.7505E-01 | -8.898E-02 | -8.4614E-02 | -8.1561E-03 | 4.009E-02 | 3.0879E-02 |
| 5 | 100.02 | -2.8106E-02 | -1.1684E-01 | -1.0823E-01 | 1.7635E-01 | -5.9108E-02 | -2.5327E-02 | 7.6451E-02 |
| 6 | 145.13 | -1.4897E-01 | -1.3553E-01 | -8.0848E-02 | 1.9595E-01 | 2.0019E-01 | -1.2122E-02 | -1.2394E-01 |
| 7 | 3.8888 | -5.0585E-02 | -7.5775E-02 | 2.1082E-02 | 8.5102E-02 | 2.6198E-02 | -5.2499E-02 | 3.2065E-02 |
| 8 | -2.3582 | -1.1929E-01 | 3.0579E-02 | 1.1021E-02 | -4.5194E-02 | -2.5273E-02 | 8.1112E-02 | -5.8099E-03 |
| 9 | 1.5419 | -1.0923E-01 | 5.6708E-02 | 2.6247E-02 | 1.0244E-02 | 1.3142E-02 | 5.7469E-03 | -3.253E-03 |
| 10 | -5.9933 | -7.7307E-03 | 4.7241E-03 | 8.9972E-03 | -1.6613E-03 | -5.2367E-03 | -1.9339E-03 | 8.557E-04 |
| 11 | -3.8905 | 4.3434E-02 | -1.7087E-02 | -1.5949E-03 | 2.344E-04 | 1.3197E-04 | 2.7097E-05 | -4.9931E-05 |
| 12 | -7.1137 | -7.2305E-02 | 1.1056E-02 | 1.1812E-04 | -4.6284E-05 | -5.5484E-06 | -2.0699E-06 | 3.2824E-07 |
| 13 | -4.4029 | -3.8282E-02 | 6.8781E-03 | -9.4851E-04 | 5.2258E-05 | -5.2537E-07 | -7.344E-08 | 8.8011E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.238 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.97 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
