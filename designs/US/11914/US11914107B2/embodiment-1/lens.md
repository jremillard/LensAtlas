# Miniature camera lens, 9 elements, 6.735 mm, f/1.7

- lens: US11914107B2/embodiment-1
- source: US11914107B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.735
- f_number: 1.7
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 6.735 mm at f/1.7, with a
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
| 1 | infinity | -0.773 | air | stop in the patent, stop |
| 2 | 2.926 | 0.695 | 1.5444 / 56.43 | 1 in the patent, element 1, asphere |
| 3 | 3.879 | 0.074 | air | 2 in the patent, asphere |
| 4 | 4.372 | 0.5 | 1.5444 / 56.43 | 3 in the patent, element 2, asphere |
| 5 | 17.928 | 0.063 | air | 4 in the patent, asphere |
| 6 | 5.502 | 0.3 | 1.68 / 18.4 | 5 in the patent, element 3, asphere |
| 7 | 3.779 | 0.715 | air | 6 in the patent, asphere |
| 8 | 25.927 | 0.455 | 1.5444 / 56.43 | 7 in the patent, element 4, asphere |
| 9 | 24.691 | 0.283 | air | 8 in the patent, asphere |
| 10 | 26.805 | 0.4 | 1.5444 / 56.43 | 9 in the patent, element 5, asphere |
| 11 | -10.275 | 0.134 | air | 10 in the patent, asphere |
| 12 | -5.991 | 0.38 | 1.6023 / 28.29 | 11 in the patent, element 6, asphere |
| 13 | -14.992 | 0.366 | air | 12 in the patent, asphere |
| 14 | -10.342 | 0.4 | 1.68 / 18.4 | 13 in the patent, element 7, asphere |
| 15 | -15.327 | 0.051 | air | 14 in the patent, asphere |
| 16 | 3.721 | 0.656 | 1.5444 / 56.43 | 15 in the patent, element 8, asphere |
| 17 | 268.037 | 1.39 | air | 16 in the patent, asphere |
| 18 | -9.852 | 0.697 | 1.5444 / 56.43 | 17 in the patent, element 9, asphere |
| 19 | 3.773 | 0.5 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.207 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.059585 | -6.5076E-04 | 1.6555E-04 | 9.8866E-06 | -2.1605E-06 | -1.275E-06 | 0 | 0 |
| 3 | -4.7623 | 1.9565E-04 | -2.5231E-03 | -1.5161E-03 | 1.0816E-03 | -2.7288E-04 | 4.7627E-05 | -4.2645E-06 |
| 4 | -8.4654 | 6.5198E-03 | -4.7141E-03 | -4.1929E-04 | 6.5713E-04 | -9.575E-05 | 6.179E-06 | 0 |
| 5 | 0.10846 | -3.4524E-03 | 6.9076E-03 | -4.0202E-03 | 1.4802E-03 | -3.1691E-04 | 3.2114E-05 | 2.178E-07 |
| 6 | -2.3474 | -2.3298E-02 | 1.0614E-02 | -3.8951E-03 | 6.2716E-04 | 1.7718E-05 | -9.7875E-06 | 0 |
| 7 | 1.5365 | -2.3583E-02 | 5.4519E-03 | -9.686E-04 | -2.4704E-04 | 1.8256E-04 | -2.0049E-05 | 0 |
| 8 | -0.054686 | -1.3809E-02 | 3.3845E-03 | -4.0607E-03 | 1.9584E-03 | -6.8218E-04 | 1.2359E-04 | -6.6464E-06 |
| 9 | 9.9231 | -2.6691E-02 | 1.0799E-02 | -8.8164E-03 | 4.2121E-03 | -1.3409E-03 | 2.1574E-04 | -1.191E-05 |
| 10 | 0.16528 | -3.5413E-02 | -4.3535E-03 | 8.6702E-03 | -9.9717E-03 | 5.9014E-03 | -1.8454E-03 | 2.9051E-04 |
| 11 | 6.3102 | 1.0165E-02 | -3.8303E-02 | 1.7389E-02 | -5.5836E-03 | 1.9939E-03 | -5.4016E-04 | 7.6465E-05 |
| 12 | 0.77187 | 3.8475E-02 | -5.265E-02 | 2.8068E-02 | -7.4528E-03 | 9.7733E-04 | -2.0063E-05 | -1.1758E-05 |
| 13 | 5.9878 | -2.5794E-03 | -2.9636E-02 | 2.6089E-02 | -1.1689E-02 | 3.0884E-03 | -4.9031E-04 | 4.5974E-05 |
| 14 | 4.1915 | 3.0544E-03 | -5.3405E-03 | 6.279E-03 | -3.2703E-03 | 8.7852E-04 | -1.3445E-04 | 1.1914E-05 |
| 15 | 9.4545 | -8.4024E-03 | 4.3253E-03 | 1.3161E-04 | -6.6357E-04 | 2.0605E-04 | -3.0003E-05 | 2.3583E-06 |
| 16 | -0.6615 | -1.0831E-02 | -1.966E-03 | 9.1373E-04 | -1.7145E-04 | 1.7458E-05 | -1.0877E-06 | 4.3204E-08 |
| 17 | -10 | 2.2936E-02 | -1.1195E-02 | 2.7574E-03 | -3.9368E-04 | 3.347E-05 | -1.7057E-06 | 5.0394E-08 |
| 18 | -8.0938 | -3.2265E-02 | 3.7849E-03 | -1.5547E-04 | 4.8219E-06 | -6.7354E-07 | 6.0557E-08 | -2.5737E-09 |
| 19 | -0.97355 | -3.4728E-02 | 5.9698E-03 | -8.1979E-04 | 8.3493E-05 | -5.9187E-06 | 2.7577E-07 | -7.9852E-09 |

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
| 10 | -1.7946E-05 | 0 |
| 11 | -4.1514E-06 | 0 |
| 12 | 1.5079E-06 | -6.1664E-08 |
| 13 | -2.353E-06 | 5.0819E-08 |
| 14 | -5.7019E-07 | 1.1404E-08 |
| 15 | -9.6627E-08 | 1.6209E-09 |
| 16 | -1.0224E-09 | 1.089E-11 |
| 17 | -7.7503E-10 | 4.5336E-12 |
| 18 | 5.3531E-11 | -4.4654E-13 |
| 19 | 1.2988E-10 | -9.0437E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.735 | mm | 0.0269 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.0 deg | 6 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
