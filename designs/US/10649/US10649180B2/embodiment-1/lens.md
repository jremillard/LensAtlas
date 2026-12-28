# Miniature camera lens, 6 elements, 3.725 mm, f/2.2

- lens: US10649180B2/embodiment-1
- source: US10649180B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.725
- f_number: 2.2
- half_field_deg: 38.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.725 mm at f/2.2, with a half field of
38.48 degrees.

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
- Half field: 38.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 2.688 | 0.24 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.798 | 0.04 | air | 2 in the patent, asphere |
| 4 | 1.199 | 0.2 | 1.5533 / 71.68 | 3 in the patent, element 2, asphere |
| 5 | 1.834 | 0.21 | air | 4 in the patent, asphere |
| 6 | 2.599 | 0.295 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.665 | 0.089 | air | 6 in the patent, asphere |
| 8 | 4.981 | 0.748 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.327 | 0.788 | air | 8 in the patent, asphere |
| 10 | -2.431 | 0.448 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.333 | 0.396 | air | 10 in the patent, asphere |
| 12 | 3.541 | 0.538 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.069 | 0.498 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.70132 | -2.9766E-02 | 1.1955E-01 | -1.1838E-01 | 1.3197E-01 | 2.5566E-02 | -1.2466E-01 | 1.1649E-01 |
| 3 | -13.439 | -2.0885E-01 | 1.6101E-01 | 2.6649E-01 | -2.9832E-01 | -8.9303E-02 | 1.2675E-02 | 3.6833E-01 |
| 4 | 0.16194 | -3.5163E-01 | 3.7194E-02 | -1.1669E-01 | -1.3181E-01 | -2.6832E-02 | 2.1394E-01 | 0 |
| 5 | 0.99745 | 1.2417E-01 | -3.401E-01 | 1.1256E-02 | 7.3411E-02 | 1.2791E-03 | -1.7857E-02 | -3.8547E-02 |
| 6 | -0.98578 | -2.4686E-01 | 1.5112E-01 | -1.1448E-02 | -1.1994E-02 | -3.6388E-02 | -3.3911E-02 | 0 |
| 7 | 0.034687 | -2.5496E-01 | 1.3583E-01 | -5.0798E-02 | -1.6269E-02 | -1.5288E-03 | 9.5531E-03 | -2.8663E-03 |
| 8 | -4.2671 | 4.5887E-02 | -1.1704E-02 | -1.6905E-02 | 4.0874E-03 | 4.268E-03 | -7.5853E-04 | -3.5519E-04 |
| 9 | -0.82406 | -1.094E-02 | 4.3296E-03 | -8.8533E-03 | 2.0132E-03 | 2.5935E-03 | 5.5513E-04 | -2.6461E-04 |
| 10 | 0 | 4.4455E-02 | -3.0947E-03 | 3.6237E-03 | -2.6768E-03 | 5.7161E-04 | 1.5682E-05 | 0 |
| 11 | -1.0776 | 7.936E-02 | -1.1006E-02 | 3.6992E-03 | 6.7937E-04 | -4.6638E-05 | -7.419E-05 | 0 |
| 12 | -54.114 | -8.6262E-02 | 1.5384E-02 | -1.3801E-03 | -3.6317E-04 | 3.4574E-05 | 2.7315E-05 | -5.1011E-06 |
| 13 | -4.5909 | -5.4012E-02 | 1.5039E-02 | -2.8586E-03 | 2.1531E-04 | 1.4367E-05 | -4.5443E-06 | 2.8261E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.725 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.475 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
