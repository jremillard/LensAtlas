# Miniature camera lens, 6 elements, 4.002 mm, f/2.2

- lens: US10935763B2/embodiment-1
- source: US10935763B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.002
- f_number: 2.2
- half_field_deg: 44.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.002 mm at f/2.2, with a half field of
44.08 degrees.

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
- Half field: 44.075 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.103 | 0.422 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 11.082 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.995 | 0.25 | 1.8081 / 22.76 | 3 in the patent, element 2, asphere |
| 5 | 3.787 | 0.361 | air | 4 in the patent, asphere |
| 6 | -4.088 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -14.958 | 0.057 | air | 6 in the patent, asphere |
| 8 | 6.197 | 0.513 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -10.418 | 0.741 | air | 8 in the patent, asphere |
| 10 | -124.727 | 0.539 | 1.755 / 52.32 | 9 in the patent, element 5, asphere |
| 11 | -2.531 | 0.87 | air | 10 in the patent, asphere |
| 12 | -1.611 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.684 | 0.14 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17929 | 1.3099E-02 | 9.9201E-03 | -1.3792E-02 | 1.722E-02 | -3.5382E-03 | -2.1E-03 | 1.147E-03 |
| 3 | -179.51 | 3.3344E-03 | -7.1599E-03 | 1.931E-02 | 3.741E-03 | -1.1352E-02 | 1.6527E-02 | -6.8587E-03 |
| 4 | -26.186 | -3.1048E-02 | -8.1356E-03 | 6.5674E-03 | 1.6064E-02 | 5.2109E-03 | -1.0762E-02 | -7.7927E-04 |
| 5 | 0.93732 | -6.4047E-02 | -1.7057E-02 | -1.3505E-03 | -1.0383E-02 | 6.8327E-05 | 1.3105E-02 | -1.4049E-02 |
| 6 | 7.8643 | -2.8098E-02 | -3.2609E-02 | -3.5477E-02 | 1.4053E-02 | -1.5054E-02 | -3.1913E-02 | 3.0383E-02 |
| 7 | 114.44 | -3.8867E-02 | 2.9828E-02 | 1.519E-02 | -2.0627E-02 | 3.753E-03 | -1.4163E-03 | 2.045E-03 |
| 8 | -3.3457 | -9.8652E-02 | 5.4193E-02 | -4.1661E-03 | -2.9989E-03 | -1.5439E-04 | -1.6788E-04 | 3.3718E-04 |
| 9 | -19.688 | -6.5172E-02 | -1.0211E-02 | -1.5124E-04 | 3.4897E-03 | -2.5638E-04 | 2.6616E-04 | 2.3745E-04 |
| 10 | 0 | -1.077E-02 | 2.8517E-03 | -3.3271E-03 | 3.0881E-04 | 6.9965E-06 | 5.3976E-06 | -2.9346E-07 |
| 11 | -0.21949 | 2.233E-02 | 4.935E-03 | -1.9495E-03 | 2.7827E-04 | -1.7456E-06 | -3.2947E-07 | -2.7908E-07 |
| 12 | -3.0409 | -4.0261E-02 | 8.1762E-03 | 1.3152E-04 | -6.5838E-05 | -6.8082E-06 | 1.2044E-06 | -3.5561E-08 |
| 13 | 3.4701 | -3.0425E-02 | 3.6931E-03 | -3.197E-04 | 7.6228E-06 | -4.4009E-06 | 8.1749E-07 | -4.4218E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.002 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
