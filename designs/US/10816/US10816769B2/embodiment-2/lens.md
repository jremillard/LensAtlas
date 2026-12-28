# Miniature camera lens, 6 elements, 3.421 mm, f/2.2

- lens: US10816769B2/embodiment-2
- source: US10816769B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.421
- f_number: 2.2
- half_field_deg: 40.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.421 mm at f/2.2, with a half field of
40.56 degrees.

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
- Half field: 40.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop in the patent, stop |
| 2 | 1.959 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.331 | 0.089 | air | 2 in the patent, asphere |
| 4 | 2.126 | 0.266 | 1.801 / 34.967 | 3 in the patent, element 2, asphere |
| 5 | 4.514 | 0.073 | air | 4 in the patent, asphere |
| 6 | 2.638 | 0.448 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | -297.917 | 0.494 | air | 6 in the patent, asphere |
| 8 | -5.608 | 0.368 | 1.535 / 56.115 | 7 in the patent, element 4, asphere |
| 9 | -2.229 | 0.434 | air | 8 in the patent, asphere |
| 10 | -0.68 | 0.227 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -0.962 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.51 | 0.93 | 1.535 / 56.115 | 11 in the patent, element 6, asphere |
| 13 | 1.429 | 0.817 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.3414 | -1.4957E-01 | 1.7091E-01 | -2.0809E-01 | 1.5634E-01 | 7.8422E-02 | -1.268E-01 | 1.29E-02 |
| 3 | -2.885 | -1.5179E-01 | 2.4342E-01 | -1.0249E-01 | -3.6718E-01 | 1.8105E-01 | 7.3246E-01 | -6.3368E-01 |
| 4 | 3.6148 | -1.2961E-01 | 1.8165E-01 | -2.1895E-01 | -1.0451E-01 | -7.0732E-02 | -1.7436E-01 | 3.3136E-01 |
| 5 | -127.55 | 1.1265E-01 | 2.1722E-02 | 9.955E-02 | -2.7711E-01 | -3.0429E-01 | 2.7603E-01 | 1.9046E-01 |
| 6 | 4.7374 | -9.7605E-02 | 2.4951E-01 | -3.051E-01 | -5.1433E-02 | 1.1438E-01 | 1.1065E-01 | -2.1707E-01 |
| 7 | 0 | -9.3432E-02 | -3.0579E-02 | -3.6235E-02 | -5.5872E-03 | -2.028E-02 | 7.4155E-02 | -1.1073E-01 |
| 8 | -0.72381 | -1.4032E-01 | -7.4584E-02 | -3.2743E-02 | -3.1215E-02 | 3.2032E-02 | 3.671E-02 | 7.2584E-03 |
| 9 | 2.5884 | -7.3588E-02 | 7.3773E-03 | -1.9382E-02 | -1.0536E-02 | 3.3546E-02 | 3.1925E-02 | -1.7224E-02 |
| 10 | -3.3811 | -7.4642E-02 | -2.8013E-03 | -1.4914E-02 | 1.017E-02 | 1.0891E-02 | -1.4807E-03 | -6.5319E-03 |
| 11 | -3.1751 | -1.7868E-02 | -1.2705E-02 | 7.0942E-03 | 2.5108E-03 | 1.0671E-03 | 6.7301E-04 | -2.5984E-04 |
| 12 | -12.393 | -1.1768E-01 | 1.7634E-02 | 7.726E-04 | 1.0525E-04 | -1.606E-05 | -2.4402E-05 | 3.6937E-06 |
| 13 | -4.846 | -5.6094E-02 | 1.3147E-02 | -2.2241E-03 | 1.5427E-04 | 1.599E-06 | -8.3987E-07 | 2.5076E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.421 | mm | 0.0137 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.56 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
