# Miniature camera lens, 9 elements, 6.734 mm, f/1.7

- lens: US11914107B2/embodiment-2
- source: US11914107B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.734
- f_number: 1.7
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 6.734 mm at f/1.7, with a
half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.772 | air | stop in the patent, stop |
| 2 | 2.949 | 0.753 | 1.5444 / 56.43 | 1 in the patent, element 1, asphere |
| 3 | 4.771 | 0.086 | air | 2 in the patent, asphere |
| 4 | 5.491 | 0.44 | 1.5444 / 56.43 | 3 in the patent, element 2, asphere |
| 5 | 17.913 | 0.094 | air | 4 in the patent, asphere |
| 6 | 5.643 | 0.3 | 1.68 / 18.4 | 5 in the patent, element 3, asphere |
| 7 | 3.846 | 0.683 | air | 6 in the patent, asphere |
| 8 | 22.468 | 0.46 | 1.5444 / 56.43 | 7 in the patent, element 4, asphere |
| 9 | 23.864 | 0.298 | air | 8 in the patent, asphere |
| 10 | 35.04 | 0.388 | 1.5444 / 56.43 | 9 in the patent, element 5, asphere |
| 11 | -9.561 | 0.133 | air | 10 in the patent, asphere |
| 12 | -6.013 | 0.38 | 1.6023 / 28.29 | 11 in the patent, element 6, asphere |
| 13 | -16.027 | 0.381 | air | 12 in the patent, asphere |
| 14 | -9.89 | 0.4 | 1.68 / 18.4 | 13 in the patent, element 7, asphere |
| 15 | -14.317 | 0.055 | air | 14 in the patent, asphere |
| 16 | 3.632 | 0.688 | 1.5444 / 56.43 | 15 in the patent, element 8, asphere |
| 17 | 135.385 | 1.373 | air | 16 in the patent, asphere |
| 18 | -9.894 | 0.651 | 1.5444 / 56.43 | 17 in the patent, element 9, asphere |
| 19 | 3.747 | 0.5 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.202 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.082647 | -2.2895E-04 | 1.9341E-04 | -5.5016E-05 | 1.8974E-05 | -3.4761E-06 | 0 | 0 |
| 3 | -4.6172 | -9.9061E-04 | -3.0477E-03 | -4.7415E-04 | 7.5257E-04 | -2.2022E-04 | 3.6163E-05 | -2.804E-06 |
| 4 | -8.9094 | 4.0072E-03 | -4.1842E-03 | -5.7119E-05 | 6.9384E-04 | -1.6257E-04 | 1.5451E-05 | 0 |
| 5 | 10 | 1.7785E-04 | 2.8142E-03 | -1.4245E-03 | 3.747E-04 | -4.3293E-06 | -1.8196E-05 | 3.5845E-06 |
| 6 | -2.9423 | -2.1922E-02 | 8.5462E-03 | -3.0503E-03 | 4.8419E-04 | 2.5413E-05 | -9.7738E-06 | 0 |
| 7 | 1.5221 | -2.4612E-02 | 6.1245E-03 | -1.5242E-03 | 6.9679E-05 | 9.5702E-05 | -1.0962E-05 | 0 |
| 8 | 10 | -1.3189E-02 | 2.8398E-03 | -3.2508E-03 | 1.3494E-03 | -4.1694E-04 | 6.1367E-05 | -9.5712E-07 |
| 9 | 9.6991 | -2.4589E-02 | 1.1477E-02 | -1.0384E-02 | 5.263E-03 | -1.6775E-03 | 2.6425E-04 | -1.4377E-05 |
| 10 | -0.11655 | -3.1012E-02 | -7.6875E-03 | 1.2102E-02 | -1.3425E-02 | 7.6263E-03 | -2.2864E-03 | 3.4764E-04 |
| 11 | 4.8732 | 1.9503E-02 | -5.7586E-02 | 3.6465E-02 | -1.6633E-02 | 5.7638E-03 | -1.2765E-03 | 1.5254E-04 |
| 12 | 0.5669 | 4.4584E-02 | -7.3886E-02 | 4.9637E-02 | -1.876E-02 | 4.5639E-03 | -7.3649E-04 | 7.6515E-05 |
| 13 | 5.8386 | -1.579E-03 | -3.4403E-02 | 3.0398E-02 | -1.3517E-02 | 3.5213E-03 | -5.5007E-04 | 5.0648E-05 |
| 14 | 5.9862 | 2.8601E-03 | -1.2857E-03 | 2.4792E-03 | -1.664E-03 | 4.933E-04 | -8.0303E-05 | 7.5744E-06 |
| 15 | 10 | -9.985E-03 | 8.075E-03 | -2.8295E-03 | 4.452E-04 | -3.025E-05 | 6.6053E-08 | 9.713E-08 |
| 16 | -0.64852 | -9.6338E-03 | -2.3422E-03 | 9.4538E-04 | -1.616E-04 | 1.4361E-05 | -7.0404E-07 | 1.8757E-08 |
| 17 | -10 | 2.5206E-02 | -1.2088E-02 | 3.0323E-03 | -4.5045E-04 | 4.068E-05 | -2.2543E-06 | 7.4787E-08 |
| 18 | -10 | -3.2123E-02 | 3.3243E-03 | 5.5262E-05 | -3.2632E-05 | 2.8975E-06 | -1.403E-07 | 4.1191E-09 |
| 19 | -0.91002 | -3.529E-02 | 5.7572E-03 | -7.2292E-04 | 6.6416E-05 | -4.2445E-06 | 1.7891E-07 | -4.7152E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -2.0946E-05 | 0 |
| 11 | -7.3765E-06 | 0 |
| 12 | -4.6323E-06 | 1.2317E-07 |
| 13 | -2.5379E-06 | 5.3448E-08 |
| 14 | -3.8971E-07 | 8.4508E-09 |
| 15 | -3.7848E-09 | 1.3696E-11 |
| 16 | -2.3829E-10 | 8.8307E-13 |
| 17 | -1.3605E-09 | 1.0408E-11 |
| 18 | -6.8863E-11 | 5.0121E-13 |
| 19 | 7.0457E-11 | -4.5602E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.734 | mm | 0.0269 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.0 deg | 6 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
