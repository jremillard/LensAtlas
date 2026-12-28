# Miniature camera lens, 6 elements, 3.816 mm, f/2.15

- lens: US10409039B2/embodiment-3
- source: US10409039B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.816
- f_number: 2.15
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.816 mm at f/2.15, with a half field of
37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.886 | 0.23 | 1.7618 / 26.61 | 1 in the patent, element 1, asphere |
| 3 | 1.782 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.67 | 0.595 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -4.554 | 0.634 | air | 4 in the patent, asphere |
| 6 | -10.574 | 0.226 | 2.0018 / 19.32 | 5 in the patent, element 3, asphere |
| 7 | -19.985 | 0.374 | air | 6 in the patent, asphere |
| 8 | -1.262 | 0.35 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -1.76 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.707 | 0.897 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.137 | 0.418 | air | 10 in the patent, asphere |
| 12 | -2.562 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.812 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -42.575 | 7.8786E-02 | -2.8014E-01 | 2.214E-01 | 2.2319E-02 | -1.5901E-01 | 3.9272E-02 | 3.1366E-02 |
| 3 | -13.054 | -2.6426E-02 | -6.7119E-02 | 4.2763E-02 | 2.8678E-02 | -2.3137E-03 | -7.747E-02 | 4.8177E-02 |
| 4 | -9.3982 | 7.8482E-03 | 4.1423E-02 | -2.7989E-02 | 3.8848E-02 | -7.9127E-03 | -3.7635E-02 | 2.3373E-02 |
| 5 | -1.4282 | -5.4805E-02 | 2.606E-02 | -1.2327E-02 | -1.5798E-02 | 6.3961E-02 | -5.7762E-02 | 1.9366E-02 |
| 6 | -53.63 | -2.3965E-01 | 7.8332E-02 | 4.9952E-02 | -1.0391E-01 | 1.7042E-02 | 6.1594E-02 | -2.5392E-02 |
| 7 | 217.47 | -2.2657E-01 | 1.4203E-01 | -5.8637E-02 | -7.662E-03 | 5.3738E-03 | 2.5933E-03 | 2.2933E-03 |
| 8 | -0.0908 | 2.103E-01 | -3.5869E-02 | 2.4712E-02 | -1.3499E-02 | -6.2453E-03 | 3.3501E-03 | 2.3222E-03 |
| 9 | -5.9798 | -1.2598E-02 | 1.7865E-02 | -4.9006E-04 | -1.6039E-03 | 2.5539E-04 | 3.8851E-04 | -1.2354E-04 |
| 10 | -0.18415 | -4.7299E-02 | 1.2675E-02 | -6.1895E-03 | 1.1442E-03 | -3.5973E-04 | 1.4659E-04 | -3.006E-05 |
| 11 | -2.2565 | 1.2336E-01 | -4.2523E-02 | 4.9237E-03 | 2.7347E-04 | -9.2918E-05 | -1.8787E-05 | 3.8106E-06 |
| 12 | -12.054 | -6.2666E-02 | 8.8376E-03 | 1.3937E-03 | -6.7257E-05 | -2.0324E-05 | -5.2778E-06 | 6.0464E-07 |
| 13 | -8.4892 | -4.5914E-02 | 1.0109E-02 | -1.3374E-03 | 5.6651E-05 | 4.4658E-06 | 2.5415E-07 | -8.9259E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.816 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
