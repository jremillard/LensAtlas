# Miniature camera lens, 6 elements, 3.658 mm, f/2.2

- lens: US10816768B2/embodiment-2
- source: US10816768B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.658
- f_number: 2.2
- half_field_deg: 39.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.658 mm at f/2.2, with a half field of
39.26 degrees.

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
- Half field: 39.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.872 | 0.22 | 1.923 / 18.897 | 1 in the patent, element 1, asphere |
| 3 | 1.448 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.314 | 0.504 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 5.088 | 0.171 | air | 4 in the patent, asphere |
| 6 | 2.405 | 0.254 | 1.64 / 23.529 | 5 in the patent, element 3, asphere |
| 7 | 2.329 | 0.302 | air | 6 in the patent, asphere |
| 8 | -7.097 | 0.494 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.231 | 0.392 | air | 8 in the patent, asphere |
| 10 | -0.891 | 0.259 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.091 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.699 | 0.867 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.172 | 0.863 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28691 | -1.071E-01 | 4.2569E-02 | -3.41E-02 | -2.3926E-02 | 9.4626E-03 | 1.0205E-01 | -8.3698E-02 |
| 3 | -3.5268 | -1.6879E-01 | 1.7828E-01 | -7.6102E-03 | -2.4413E-01 | 1.0114E-01 | 3.9947E-01 | -3.4701E-01 |
| 4 | 0.58449 | -3.1838E-01 | 3.1258E-01 | -1.8091E-01 | -1.2842E-01 | 1.1703E-01 | 1.3869E-01 | -1.7255E-01 |
| 5 | -74.559 | -3.6492E-02 | 2.2368E-03 | -6.2334E-02 | -2.7185E-02 | 9.4092E-02 | 1.3936E-02 | -2.4683E-02 |
| 6 | -3.0801 | -1.9034E-01 | -2.3926E-02 | -8.8054E-02 | 6.311E-02 | 1.0253E-01 | -4.6764E-02 | 2.0736E-02 |
| 7 | -1.1777 | -9.3862E-02 | -6.715E-02 | 5.7737E-02 | 8.2559E-02 | -5.2637E-02 | -7.4332E-02 | 9.3812E-02 |
| 8 | 0 | -8.6317E-02 | 7.5448E-04 | 2.6976E-02 | 3.3026E-03 | -8.8617E-04 | -4.9102E-03 | -1.9463E-02 |
| 9 | 2.4237 | -1.0084E-01 | 5.0099E-02 | 1.5808E-02 | 3.3125E-03 | 5.7194E-03 | 2.9735E-03 | -1.7235E-03 |
| 10 | -4.3096 | -8.4593E-02 | 8.7875E-03 | 2.5107E-03 | -3.1963E-03 | -2.891E-03 | -7.3866E-04 | 1.2951E-03 |
| 11 | -3.3169 | 1.2634E-02 | -2.5619E-02 | 2.9446E-04 | 9.0815E-04 | 2.2207E-04 | 7.6032E-05 | -4.0082E-05 |
| 12 | -12.08 | -1.0222E-01 | 1.6139E-02 | 1.4487E-04 | -3.8807E-05 | 1.4411E-05 | -2.3725E-06 | -5.5884E-07 |
| 13 | -5.4917 | -4.3703E-02 | 8.4361E-03 | -1.2007E-03 | 5.6302E-05 | -2.839E-06 | 3.2896E-07 | 4.1113E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.658 | mm | 0.0146 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.255 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
