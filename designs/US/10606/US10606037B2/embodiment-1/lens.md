# Miniature camera lens, 6 elements, 4.134 mm, f/2.2

- lens: US10606037B2/embodiment-1
- source: US10606037B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.134
- f_number: 2.2
- half_field_deg: 43.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.134 mm at f/2.2, with a half field of
43.19 degrees.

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
- Half field: 43.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.166 | air | stop in the patent, stop |
| 2 | 1.967 | 0.458 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 6.567 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.802 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.859 | 0.427 | air | 4 in the patent, asphere |
| 6 | -4.602 | 0.21 | 1.9229 / 18.9 | 5 in the patent, element 3, asphere |
| 7 | -10.868 | 0.113 | air | 6 in the patent, asphere |
| 8 | 6.356 | 0.395 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | -78.125 | 0.719 | air | 8 in the patent, asphere |
| 10 | 12.294 | 0.66 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.231 | 0.863 | air | 10 in the patent, asphere |
| 12 | -1.621 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.652 | 0.14 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0085933 | 2.4454E-03 | -6.6744E-03 | -5.0422E-04 | -1.4573E-03 | -1.1957E-02 | 2.1313E-03 | -6.9335E-04 |
| 3 | 2.5695 | -4.8708E-02 | -1.9391E-03 | 1.3318E-02 | -1.7873E-02 | -6.7361E-03 | -1.9936E-03 | 5.9342E-03 |
| 4 | -16.313 | -2.3774E-02 | 8.6708E-03 | 2.0574E-02 | 9.9206E-03 | -4.7213E-03 | -3.1646E-03 | 2.1335E-03 |
| 5 | 0 | -6.6995E-03 | 2.3559E-03 | 1.6269E-02 | 2.5684E-03 | 7.7036E-03 | 6.921E-03 | -3.7232E-03 |
| 6 | 12.113 | -3.3603E-02 | -1.0471E-02 | -1.4681E-03 | 1.3297E-04 | -7.4453E-04 | 4.2518E-03 | 7.375E-03 |
| 7 | 74.766 | -5.9248E-02 | 3.0523E-02 | 1.5245E-03 | -9.2257E-03 | 8.2784E-03 | -3.1199E-03 | 1.4198E-03 |
| 8 | 1.3579 | -1.0027E-01 | 4.3662E-02 | -2.6246E-03 | -1.1139E-03 | 2.7489E-04 | 1.2905E-04 | -2.8674E-05 |
| 9 | 0 | -6.8882E-02 | 7.6874E-03 | -1.0356E-03 | 3.0016E-03 | -3.0303E-04 | 2.3665E-04 | -2.1874E-05 |
| 10 | 11.857 | -3.007E-02 | 6.5642E-03 | -3.7357E-03 | 3.2671E-04 | 1.4425E-05 | -7.5773E-07 | 4.5102E-08 |
| 11 | -0.3534 | 2.32E-02 | 4.9369E-03 | -1.6764E-03 | 2.7625E-04 | -5.5343E-06 | -1.2401E-06 | -1.6992E-07 |
| 12 | -2.9614 | -3.928E-02 | 7.5575E-03 | 1.0595E-04 | -6.2392E-05 | -5.6716E-06 | 1.3016E-06 | -5.6259E-08 |
| 13 | 3.459 | -2.9626E-02 | 2.9995E-03 | -2.2977E-04 | 9.1704E-06 | -4.7844E-06 | 7.8472E-07 | -4.1126E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.134 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.19 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
