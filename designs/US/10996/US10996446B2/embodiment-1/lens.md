# Miniature camera lens, 6 elements, 3.344 mm, f/2.2

- lens: US10996446B2/embodiment-1
- source: US10996446B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.344
- f_number: 2.2
- half_field_deg: 41.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.344 mm at f/2.2, with a half field of
41.25 degrees.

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
- Half field: 41.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.585 | 0.209 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.186 | 0.101 | air | 2 in the patent, asphere |
| 4 | 1.993 | 0.27 | 1.702 / 41.239 | 3 in the patent, element 2, asphere |
| 5 | 3.948 | 0.115 | air | 4 in the patent, asphere |
| 6 | 2.292 | 0.416 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 14.102 | 0.357 | air | 6 in the patent, asphere |
| 8 | -6.983 | 0.358 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.223 | 0.47 | air | 8 in the patent, asphere |
| 10 | -0.729 | 0.256 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -1.075 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.916 | 1.047 | 1.72 / 41.978 | 11 in the patent, element 6, asphere |
| 13 | 1.772 | 0.761 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5811 | -1.3233E-01 | 1.4603E-01 | -1.9325E-01 | 1.6846E-02 | 1.8122E-01 | 1.2108E-01 | -2.818E-01 |
| 3 | -2.3493 | -1.3911E-01 | 2.3685E-01 | -1.6341E-01 | -3.6442E-01 | 2.4341E-01 | 7.8048E-01 | -8.4112E-01 |
| 4 | 2.5659 | -1.8366E-01 | 2.2607E-01 | -1.2629E-01 | -1.4265E-01 | -1.0464E-01 | -6.3672E-02 | 2.7315E-01 |
| 5 | -105.03 | 4.0404E-02 | 1.3694E-02 | 1.7016E-01 | 6.4834E-02 | -4.3759E-01 | -4.2912E-01 | 8.2968E-01 |
| 6 | 0.43671 | -1.4163E-01 | 2.3605E-01 | -1.6618E-01 | -5.3424E-02 | 1.7481E-02 | 9.4277E-02 | -1.5675E-01 |
| 7 | -52.603 | -1.0168E-01 | -3.1763E-02 | -1.8606E-02 | -2.2816E-02 | 2.6149E-02 | -2.4513E-02 | -4.0378E-02 |
| 8 | 2.644 | -1.4159E-01 | -5.4512E-02 | -1.5799E-02 | -2.1074E-02 | 8.3737E-02 | 7.5342E-02 | -5.6623E-02 |
| 9 | 2.7413 | -6.8638E-02 | 8.385E-03 | -3.2204E-03 | -4.0724E-03 | 3.1526E-02 | 3.0316E-02 | -1.181E-02 |
| 10 | -3.5923 | -6.1779E-02 | -1.3632E-02 | -7.7234E-03 | 9.154E-03 | 1.95E-03 | -6.5685E-03 | -1.8536E-03 |
| 11 | -2.9632 | -8.3783E-03 | -1.1743E-02 | 6.963E-03 | 2.8602E-03 | 1.1371E-03 | 6.8053E-04 | -1.2802E-04 |
| 12 | -18.927 | -1.1023E-01 | 1.5656E-02 | 1.0438E-03 | 7.9441E-05 | -1.6211E-05 | -1.6527E-05 | 2.0684E-06 |
| 13 | -6.8539 | -5.3044E-02 | 1.2305E-02 | -2.1541E-03 | 1.5335E-04 | 2.5522E-06 | -7.0944E-07 | -3.0936E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.344 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.25 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
