# Miniature camera lens, 6 elements, 3.781 mm, f/2.1

- lens: US10520706B2/embodiment-1
- source: US10520706B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.781
- f_number: 2.1
- half_field_deg: 38.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.781 mm at f/2.1, with a half field of
38.18 degrees.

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
- Half field: 38.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.2035 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.7126 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.6751 | 0.6 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -15.7147 | 0.549 | air | 4 in the patent, asphere |
| 6 | -12.5043 | 0.28 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 27.2801 | 0.256 | air | 6 in the patent, asphere |
| 8 | -2.4122 | 0.695 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.831 | 0.03 | air | 8 in the patent, asphere |
| 10 | 5.4003 | 0.485 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -9.3741 | 0.65 | air | 10 in the patent, asphere |
| 12 | -1.7914 | 0.23 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.4162 | 0.149 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.5667 | -5.3831E-02 | -1.8752E-02 | -2.5389E-03 | -9.9289E-02 | 2.3842E-01 | -2.3742E-01 | 8.944E-02 |
| 3 | -4.2859 | -1.8384E-02 | 2.006E-02 | -2.454E-01 | 3.8185E-01 | -3.5024E-01 | 1.7535E-01 | -3.2173E-02 |
| 4 | -5.2762 | 1.0774E-01 | 1.9705E-02 | -1.2148E-01 | 1.6837E-01 | -7.2334E-02 | -1.2339E-02 | 1.3137E-02 |
| 5 | -105.9 | -3.0131E-02 | 8.253E-03 | 1.0733E-01 | -1.9725E-01 | 3.0324E-01 | -2.6004E-01 | 7.9441E-02 |
| 6 | 44.649 | -1.9563E-01 | -3.6368E-03 | 7.7628E-02 | -3.879E-02 | -1.6583E-02 | 5.1431E-02 | -4.3956E-02 |
| 7 | 71.142 | -1.331E-01 | 1.4959E-02 | 1.9789E-02 | 5.5829E-03 | 2.1522E-03 | -5.725E-03 | 5.9336E-04 |
| 8 | 2.8792 | 1.0535E-01 | -6.1543E-02 | 1.4838E-02 | 7.0705E-03 | -2.8394E-03 | -2.8135E-03 | 3.6333E-03 |
| 9 | -4.2769 | -7.4036E-02 | 2.4E-02 | -5.0115E-03 | -2.3526E-03 | -7.0237E-04 | 9.0909E-05 | 3.1224E-04 |
| 10 | 3.2669 | -5.089E-02 | 5.4739E-03 | -3.669E-03 | -7.8098E-04 | 1.7406E-04 | 8.7826E-05 | -1.1894E-05 |
| 11 | 21.465 | 3.4914E-03 | -1.0905E-02 | 1.6529E-04 | 2.3567E-04 | 3.5665E-05 | 5.8132E-06 | 9.6779E-08 |
| 12 | -4.2343 | -6.3155E-02 | 7.6818E-03 | 1.4122E-03 | -6.3708E-05 | -2.9032E-05 | -3.7683E-06 | 1.1331E-06 |
| 13 | -2.8971 | -5.7036E-02 | 1.3694E-02 | -1.7383E-03 | 2.0809E-05 | 7.9437E-06 | 4.9378E-07 | -1.1144E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.781 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.18 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
