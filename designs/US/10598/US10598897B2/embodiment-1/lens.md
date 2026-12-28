# Miniature camera lens, 6 elements, 3.793 mm, f/2.2

- lens: US10598897B2/embodiment-1
- source: US10598897B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.793
- f_number: 2.2
- half_field_deg: 37.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.793 mm at f/2.2, with a half field of
37.98 degrees.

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
- Half field: 37.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.318 | 0.25 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.617 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.179 | 0.2 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | 1.891 | 0.255 | air | 4 in the patent, asphere |
| 6 | 2.215 | 0.212 | 2.0018 / 19.32 | 5 in the patent, element 3, asphere |
| 7 | 1.644 | 0.114 | air | 6 in the patent, asphere |
| 8 | 5.554 | 0.707 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.662 | 1.142 | air | 8 in the patent, asphere |
| 10 | -57.75 | 0.587 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.85 | 0.05 | air | 10 in the patent, asphere |
| 12 | 14.29 | 0.439 | 1.7292 / 54.67 | 11 in the patent, element 6, asphere |
| 13 | 0.795 | 0.504 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.035465 | -3.5279E-02 | 9.7705E-02 | -5.2964E-02 | 4.6346E-02 | -1.8177E-02 | 7.6823E-02 | -2.612E-02 |
| 3 | -10.952 | -2.3703E-01 | 2.242E-01 | 2.3215E-01 | -3.9794E-01 | 2.2983E-02 | 2.6167E-01 | 1.7111E-02 |
| 4 | 0.26019 | -3.8764E-01 | 1.97E-01 | -2.6251E-01 | -1.6103E-01 | 1.446E-01 | 2.2639E-01 | -1.8336E-01 |
| 5 | 0.9808 | 1.7934E-01 | -3.2348E-01 | 1.3804E-02 | 2.6471E-02 | 5.3631E-02 | -2.0575E-03 | -4.5054E-02 |
| 6 | -0.34216 | -2.2961E-01 | 1.0235E-01 | -4.8445E-03 | 3.2886E-04 | -3.0739E-02 | -2.1692E-02 | 2.0992E-02 |
| 7 | -0.27053 | -2.6915E-01 | 1.3767E-01 | -4.8165E-02 | -8.0938E-03 | -2.2828E-03 | 4.0107E-03 | 1.6585E-03 |
| 8 | -30.447 | 2.4146E-02 | -1.2317E-02 | -1.3168E-02 | 5.163E-03 | 5.5445E-03 | 8.3111E-05 | -1.096E-03 |
| 9 | 0.56671 | -2.4962E-02 | 3.8848E-03 | -4.8658E-03 | 2.6549E-04 | 1.0484E-03 | 6.8739E-04 | 1.3348E-04 |
| 10 | 0 | -1.0353E-02 | -5.6764E-03 | 8.2355E-04 | 6.6816E-05 | -1.027E-04 | -2.4707E-04 | 8.0992E-05 |
| 11 | -5.9107 | 7.3554E-04 | -6.5895E-03 | 5.4327E-03 | -3.4686E-04 | -1.5431E-04 | -3.0388E-05 | 1.2421E-05 |
| 12 | 21.005 | -8.6056E-02 | 1.453E-02 | 1.2818E-03 | -1.5396E-04 | -6.0369E-05 | -9.9216E-06 | 2.5137E-06 |
| 13 | -6.2509 | -4.9023E-02 | 1.2487E-02 | -2.0596E-03 | 1.2543E-04 | 1.3599E-05 | -2.8811E-06 | 1.306E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.793 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.98 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
