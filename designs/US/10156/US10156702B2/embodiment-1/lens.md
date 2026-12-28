# Miniature camera lens, 6 elements, 4.36 mm, f/1.95

- lens: US10156702B2/embodiment-1
- source: US10156702B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 1.95
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
4.36 mm at f/1.95, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.408 | air | stop |
| 2 | 1.697 | 0.509 | 1.545 / 56 | element 1, asphere |
| 3 | 4.524 | 0.135 | air | asphere |
| 4 | 7.141 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.756 | 0.163 | air | asphere |
| 6 | 2.653 | 0.487 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.96 | 0.474 | air | asphere |
| 8 | 8.319 | 0.32 | 1.584 / 28.2 | element 4, asphere |
| 9 | 7.472 | 0.457 | air | asphere |
| 10 | 4.19 | 0.513 | 1.544 / 55.9 | element 5, asphere |
| 11 | 45.102 | 0.392 | air | asphere |
| 12 | 3.797 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.324 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.64207 | 1.8711E-02 | -2.6526E-04 | 1.3869E-02 | -2.3039E-02 | 1.5196E-02 | -4.5223E-03 | 0 |
| 3 | -19.973 | 1.608E-02 | 3.418E-02 | -1.2118E-01 | 9.8734E-02 | -2.3116E-02 | -1.2134E-03 | 0 |
| 4 | 2.6589 | -7.6149E-02 | 1.547E-01 | -2.989E-01 | 3.0873E-01 | -1.3671E-01 | 2.1513E-02 | 0 |
| 5 | -3.3602 | -9.2281E-02 | 2.03E-01 | -3.5097E-01 | 4.0023E-01 | -2.1445E-01 | 4.4965E-02 | 0 |
| 6 | 2.4834 | -1.0105E-01 | 5.4832E-02 | -2.1799E-02 | -2.3799E-01 | 4.5348E-01 | -3.4277E-01 | 9.452E-02 |
| 7 | -90 | -2.4082E-02 | -5.6818E-02 | 1.7905E-01 | -4.126E-01 | 4.4495E-01 | -2.4547E-01 | 5.4268E-02 |
| 8 | 20.258 | -1.4655E-01 | -1.8207E-02 | 1.1969E-01 | -2.312E-01 | 1.7251E-01 | -6.2248E-02 | 8.3737E-03 |
| 9 | -3.6892 | -1.4593E-01 | -2.5615E-02 | 1.2124E-01 | -1.4413E-01 | 7.613E-02 | -1.364E-02 | 0 |
| 10 | -66.937 | 1.1522E-01 | -2.3573E-01 | 1.7639E-01 | -9.3446E-02 | 2.6517E-02 | -2.9752E-03 | 4.7927E-05 |
| 11 | -12.627 | 1.0755E-01 | -1.3433E-01 | 7.2447E-02 | -2.7237E-02 | 6.6367E-03 | -8.7028E-04 | 4.5415E-05 |
| 12 | -90 | -2.3E-01 | 9.6625E-02 | -2.3105E-02 | 4.6369E-03 | -7.4045E-04 | 7.0327E-05 | -2.7701E-06 |
| 13 | -8.2176 | -1.4802E-01 | 7.4244E-02 | -3.0435E-02 | 8.3774E-03 | -1.3674E-03 | 1.1794E-04 | -4.1045E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.75 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -145.94 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.46 | mm | 0.0677 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
