# Miniature camera lens, 6 elements, 3.677 mm, f/2.3

- lens: US11221464B2/embodiment-3
- source: US11221464B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.677
- f_number: 2.3
- half_field_deg: 41.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.677 mm at f/2.3, with a half field of
41.72 degrees.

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
- Half field: 41.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.035 | air | stop in the patent, stop |
| 2 | 2.273 | 0.369 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 2.455 | 0.098 | air | 2 in the patent, asphere |
| 4 | 1985.5 | 0.209 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.247 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.051 | 0.27 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.65 | 0.376 | air | 6 in the patent, asphere |
| 8 | 3.834 | 0.205 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 3.227 | 0.145 | air | 8 in the patent, asphere |
| 10 | -7.279 | 0.634 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.388 | 0.755 | air | 10 in the patent, asphere |
| 12 | 4.803 | 0.425 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.391 | 0.976 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.22165 | -5.1447E-02 | -2.1615E-01 | 4.643E-01 | 2.5259E-02 | -1.9665E+00 | 2.8576E+00 | -1.3435E+00 |
| 3 | -8.7442 | -1.8716E-01 | -2.0017E-01 | -1.5895E-01 | -1.105E-01 | 2.5279E-01 | 4.0722E-01 | -2.0264E-01 |
| 4 | 0 | -1.609E-01 | -1.4255E-01 | 3.9233E-04 | 3.9499E-03 | -9.3E-02 | 8.6496E-02 | 3.9082E-01 |
| 5 | 1.0892 | 4.1788E-02 | 1.4737E-02 | 1.2127E-01 | 1.1093E-01 | -3.5459E-01 | -4.1296E-01 | 6.2714E-01 |
| 6 | -2.6875 | -1.0421E-01 | 8.1258E-02 | -1.5486E-01 | 1.6165E-02 | 3.2065E-02 | 3.9422E-02 | -4.2776E-03 |
| 7 | -8.2124 | -1.1318E-03 | -3.408E-02 | -2.2354E-02 | 1.6175E-02 | 7.6176E-04 | 4.4282E-05 | 6.0167E-03 |
| 8 | -0.269 | -1.3831E-01 | 8.312E-02 | 2.2773E-02 | -2.5388E-02 | 2.041E-03 | 1.1805E-04 | -7.2717E-05 |
| 9 | -3.849 | -8.7439E-02 | 6.0518E-02 | -1.2711E-02 | 1.0459E-02 | -4.1621E-03 | -1.5204E-03 | 4.1582E-04 |
| 10 | -91.833 | 6.111E-02 | -1.2928E-02 | 2.7379E-02 | -2.7408E-02 | 1.1134E-02 | -5.4495E-04 | -5.2751E-04 |
| 11 | -4.1588 | -5.935E-02 | 3.9512E-02 | 1.6989E-02 | -7.2267E-03 | 7.7334E-04 | 1.7299E-05 | -6.1334E-05 |
| 12 | -0.70499 | -1.308E-01 | 3.0205E-02 | -4.7822E-03 | 5.5503E-04 | 2.6626E-06 | -2.7661E-06 | -1.3029E-07 |
| 13 | -4.3853 | -7.2596E-02 | 2.1977E-02 | -4.637E-03 | 5.0901E-04 | -7.529E-06 | -3.9055E-06 | 2.732E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.677 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.715 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
