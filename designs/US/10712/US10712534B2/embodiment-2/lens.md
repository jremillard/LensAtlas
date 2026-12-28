# Miniature camera lens, 6 elements, 3.945 mm, f/2.2

- lens: US10712534B2/embodiment-2
- source: US10712534B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.945
- f_number: 2.2
- half_field_deg: 44.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.945 mm at f/2.2, with a half field of
44.98 degrees.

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
- Half field: 44.975 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 2.16 | 0.39 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 7.616 | 0.035 | air | 2 in the patent, asphere |
| 4 | 4.249 | 0.215 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 3.603 | 0.403 | air | 4 in the patent, asphere |
| 6 | -5.017 | 0.232 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -31.835 | 0.04 | air | 6 in the patent, asphere |
| 8 | 10.397 | 0.509 | 1.729 / 54.04 | 7 in the patent, element 4, asphere |
| 9 | -9.949 | 0.769 | air | 8 in the patent, asphere |
| 10 | 8.136 | 0.741 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.016 | 0.817 | air | 10 in the patent, asphere |
| 12 | -2.071 | 0.227 | 1.8208 / 42.71 | 11 in the patent, element 6, asphere |
| 13 | 6.995 | 0.112 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.047842 | 1.9023E-03 | -1.5075E-04 | -6.7061E-03 | 4.1766E-03 | -8.0364E-03 | -3.0564E-03 | 6.7534E-03 |
| 3 | 9.3685 | -3.1145E-02 | -7.4376E-03 | 1.9771E-02 | -1.0107E-02 | -5.7862E-03 | 1.0551E-03 | 8.9597E-03 |
| 4 | -15.812 | -2.1149E-02 | -1.3303E-02 | 1.3572E-02 | 1.4007E-02 | 4.4737E-03 | 5.0493E-05 | -2.7096E-03 |
| 5 | 2.7203 | -4.2928E-02 | -2.3074E-02 | 5.4964E-03 | 5.8428E-04 | 8.2948E-03 | 2.0998E-03 | -3.6157E-03 |
| 6 | 17.402 | -9.2288E-03 | -4.5699E-02 | 9.4426E-03 | -3.1358E-03 | -7.9628E-03 | 1.2677E-03 | 1.03E-02 |
| 7 | 266.23 | -4.5296E-02 | 2.8142E-02 | 1.7452E-02 | -1.1411E-02 | 3.5465E-03 | -4.2703E-03 | 1.8067E-03 |
| 8 | 27.228 | -1.038E-01 | 5.6402E-02 | -3.347E-03 | -3.0139E-03 | 1.6503E-04 | -1.1675E-04 | 1.7735E-04 |
| 9 | -1.7 | -6.8645E-02 | 4.6531E-03 | -3.1395E-03 | 2.4391E-03 | -7.3964E-04 | 4.4294E-05 | 2.7929E-04 |
| 10 | 1.9816 | -3.195E-02 | 1.2013E-02 | -4.4091E-03 | 3.7304E-04 | -3.864E-05 | 9.0256E-06 | 2.2853E-07 |
| 11 | -0.58289 | 3.4796E-02 | 6.1256E-03 | -1.867E-03 | 1.8873E-04 | -7.1261E-06 | 7.8675E-08 | -4.1564E-08 |
| 12 | -4.189 | -3.0394E-02 | 5.651E-03 | 1.1127E-04 | -5.4373E-05 | -5.252E-06 | 1.3513E-06 | -7.5542E-08 |
| 13 | 3.6215 | -3.7056E-02 | 4.8799E-03 | -3.4688E-04 | -3.5508E-06 | -1.735E-06 | 5.7083E-07 | -3.2604E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.945 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.975 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
