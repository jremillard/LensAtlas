# Miniature camera lens, 6 elements, 4.038 mm, f/2.2

- lens: US10795124B2/embodiment-2
- source: US10795124B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.038
- f_number: 2.2
- half_field_deg: 43.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.038 mm at f/2.2, with a half field of
43.83 degrees.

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
- Half field: 43.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.448 | 0.35 | 1.618 / 63.4 | 1 in the patent, element 1, asphere |
| 3 | 7.828 | 0.035 | air | 2 in the patent, asphere |
| 4 | 2.445 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.932 | 0.444 | air | 4 in the patent, asphere |
| 6 | -19.069 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 10.185 | 0.05 | air | 6 in the patent, asphere |
| 8 | 10.727 | 0.589 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | -5.348 | 0.854 | air | 8 in the patent, asphere |
| 10 | 18.17 | 0.501 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.575 | 0.83 | air | 10 in the patent, asphere |
| 12 | -1.846 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.721 | 0.134 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.037579 | 2.2355E-02 | -5.5871E-03 | 2.3048E-02 | 8.3149E-03 | -1.8464E-02 | 1.2894E-02 | 0 |
| 3 | -150 | 5.6148E-02 | -1.0897E-02 | 3.2121E-02 | 2.5041E-02 | -2.4372E-02 | -4.3586E-02 | 4.4106E-02 |
| 4 | 1.0063 | -6.9901E-02 | 2.7698E-02 | 2.0755E-02 | -1.9625E-02 | -1.8131E-02 | 2.3978E-03 | 2.7189E-03 |
| 5 | 0 | -7.421E-02 | 9.8313E-03 | 1.353E-02 | -8.8266E-03 | -1.4235E-02 | 1.4624E-03 | 4.0618E-04 |
| 6 | 0 | -5.5121E-02 | -2.9694E-02 | 2.3526E-03 | -8.1786E-03 | -8.4735E-03 | 2.9688E-04 | 6.121E-03 |
| 7 | 57.438 | -8.3082E-02 | 2.3153E-02 | 3.5935E-03 | -1.2788E-02 | 6.2894E-03 | -1.1363E-03 | 0 |
| 8 | 3.8948 | -8.0782E-02 | 3.9188E-02 | -2.9348E-03 | -6.3206E-04 | 7.5048E-04 | -2.1374E-04 | 7.9929E-05 |
| 9 | -4.9371 | -6.1783E-02 | -1.9354E-04 | -3.1255E-03 | 4.1142E-03 | -1.6312E-03 | 4.8024E-05 | 3.9832E-04 |
| 10 | 83.046 | -2.9596E-02 | 5.2517E-03 | -3.4677E-03 | 9.9842E-05 | -5.4477E-06 | 1.3223E-05 | -1.2377E-06 |
| 11 | -0.51978 | 2.4828E-02 | 6.6614E-03 | -2.1155E-03 | 2.2854E-04 | -5.7291E-06 | -5.4446E-07 | 2.1355E-09 |
| 12 | -3.5512 | -3.215E-02 | 7.086E-03 | 9.5422E-05 | -6.8479E-05 | -5.8175E-06 | 1.4025E-06 | -5.7851E-08 |
| 13 | 3.5524 | -3.0375E-02 | 2.9673E-03 | -2.4099E-04 | 6.8302E-06 | -4.5358E-06 | 8.0787E-07 | -4.2259E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.038 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.83 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
