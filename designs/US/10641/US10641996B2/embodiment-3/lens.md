# Miniature camera lens, 6 elements, 4.262 mm, f/1.82

- lens: US10641996B2/embodiment-3
- source: US10641996B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.262
- f_number: 1.82
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
optical lens". It has 6 elements and 12 aspheric surfaces. The focal length is 4.262 mm at f/1.82,
with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop in the patent, stop |
| 2 | 1.63757 | 0.595 | 1.5441 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 4.15668 | 0.039 | air | 2 in the patent, asphere |
| 4 | 4.38406 | 0.235 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.55654 | 0.282 | air | 4 in the patent, asphere |
| 6 | 3.07508 | 0.441 | 1.5441 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 7.27057 | 0.464 | air | 6 in the patent, asphere |
| 8 | 4.15958 | 0.287 | 1.6398 / 23.27 | 7 in the patent, element 4, asphere |
| 9 | 3.66436 | 0.386 | air | 8 in the patent, asphere |
| 10 | 6.83702 | 0.566 | 1.5441 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -4.28035 | 0.226 | air | 10 in the patent, asphere |
| 12 | 10.4412 | 0.367 | 1.5441 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 1.42705 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.387 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0070126 | -8.1439E-03 | 2.8159E-02 | -7.6472E-02 | 9.5502E-02 | -6.6254E-02 | 1.9086E-02 | -2.649E-03 |
| 3 | -0.74194 | -1.1728E-01 | 2.7345E-01 | -4.0284E-01 | 2.9129E-01 | -9.5365E-02 | 4.512E-03 | 2.2119E-03 |
| 4 | -1.1608 | -1.7661E-01 | 4.2346E-01 | -5.5706E-01 | 3.9241E-01 | -1.0041E-01 | -1.2929E-02 | 7.2641E-03 |
| 5 | 0.40591 | -1.1549E-01 | 3.2312E-01 | -4.5718E-01 | 4.3911E-01 | -2.526E-01 | 1.1125E-01 | -2.853E-02 |
| 6 | 0.019904 | -6.4129E-02 | 3.6747E-02 | 3.3107E-02 | -2.8092E-01 | 4.5766E-01 | -3.2528E-01 | 9.0532E-02 |
| 7 | -10.425 | -5.9844E-02 | 4.5817E-03 | 8.6609E-02 | -3.224E-01 | 4.1918E-01 | -2.61E-01 | 6.5242E-02 |
| 8 | -1.6736 | -1.4568E-01 | 1.0422E-02 | 1.567E-01 | -3.5272E-01 | 3.3448E-01 | -1.6448E-01 | 3.2738E-02 |
| 9 | -0.1176 | -1.6957E-01 | 7.7561E-02 | -3.9747E-02 | 1.1292E-02 | -7.9351E-03 | 5.9298E-03 | -1.2163E-03 |
| 10 | 6.7504 | -2.9036E-03 | -4.4045E-02 | -9.7755E-03 | 2.652E-02 | -2.2877E-02 | 6.6684E-03 | 4.3169E-04 |
| 11 | -42.834 | 5.4355E-02 | -4.3147E-02 | 2.6446E-02 | -2.1743E-02 | 1.0858E-02 | -3.0671E-03 | 5.1467E-04 |
| 12 | 0.04886 | -3.0539E-01 | 1.9837E-01 | -7.7611E-02 | 2.1679E-02 | -4.5055E-03 | 7.1936E-04 | -8.7643E-05 |
| 13 | -8.3977 | -1.5011E-01 | 8.468E-02 | -3.3087E-02 | 7.523E-03 | -7.9072E-04 | -1.7779E-05 | 1.3217E-05 |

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
| 10 | -3.9579E-04 | 3.2796E-05 |
| 11 | -4.9426E-05 | 2.1096E-06 |
| 12 | 7.1648E-06 | -2.7841E-07 |
| 13 | -1.2153E-06 | 3.6925E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.262 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.585 | mm | 0.0367 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.773 | mm | 0.0782 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.445 | mm | 0.0756 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -62.163 | mm | 0.497 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.927 | mm | 0.0394 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.082 | mm | 0.0247 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 3.3 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
