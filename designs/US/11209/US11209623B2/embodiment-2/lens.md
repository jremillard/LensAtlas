# Miniature camera lens, 6 elements, 3.742 mm, f/2.03

- lens: US11209623B2/embodiment-2
- source: US11209623B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.742
- f_number: 2.03
- half_field_deg: 40.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.742 mm at f/2.03, with a half field
of 40.75 degrees.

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
- Half field: 40.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.323 | 0.249 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.71 | 0.033 | air | 2 in the patent, asphere |
| 4 | 3.392 | 0.63 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.799 | 0.02 | air | 4 in the patent, asphere |
| 6 | 3.85 | 0.323 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.037 | 0.542 | air | 6 in the patent, asphere |
| 8 | -3.224 | 0.258 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -18.283 | 0.118 | air | 8 in the patent, asphere |
| 10 | -19.325 | 0.592 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.191 | 0.648 | air | 10 in the patent, asphere |
| 12 | -14.44 | 0.353 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.648 | 0.74 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1156 | -6.2757E-02 | -1.5226E-01 | 2.1224E-01 | -7.7066E-02 | -5.7518E-01 | 9.2487E-01 | -4.1382E-01 |
| 3 | -0.92203 | -9.6897E-02 | -5.456E-02 | 3.0843E-03 | -1.515E-02 | 1.7656E-02 | 3.2559E-02 | -3.03E-02 |
| 4 | 4.9267 | 2.678E-03 | 6.0872E-02 | -6.0299E-02 | 3.8671E-02 | 1.1821E-02 | -3.2941E-02 | 1.046E-02 |
| 5 | 1.4996 | 8.7201E-03 | -7.1515E-03 | 3.7063E-02 | -3.7645E-05 | -1.0259E-02 | -1.7963E-02 | 1.1751E-02 |
| 6 | 0 | -7.4168E-02 | -4.4162E-02 | 1.1717E-02 | 1.7157E-02 | -2.4471E-03 | -2.7303E-02 | 1.9278E-02 |
| 7 | -4.0864 | 8.4017E-03 | -4.479E-02 | 2.3264E-02 | 1.3942E-02 | -8.8564E-03 | -1.0405E-02 | 7.653E-03 |
| 8 | -0.050332 | -1.3038E-01 | 5.4084E-02 | -2.9105E-03 | -1.0446E-02 | 9.1847E-03 | 2.0431E-02 | -1.4791E-02 |
| 9 | 0 | -1.9346E-01 | 1.133E-02 | 1.158E-02 | 1.5337E-03 | 1.2832E-03 | 1.1985E-03 | 8.445E-04 |
| 10 | 106.56 | -8.2744E-02 | -4.9014E-02 | 2.4823E-02 | 4.5379E-03 | -3.559E-03 | -1.6926E-03 | 7.3438E-04 |
| 11 | -2.9288 | -4.5886E-02 | 2.0613E-02 | -2.8253E-03 | -2.2571E-03 | 5.4476E-04 | 3.7324E-04 | -1.0181E-04 |
| 12 | 0 | -3.7346E-02 | 8.3096E-03 | -6.5383E-04 | 3.1228E-05 | -1.3495E-06 | -1.1826E-07 | 1.4884E-08 |
| 13 | -7.8586 | -3.1467E-02 | 5.2121E-03 | -7.0966E-04 | 4.0018E-05 | -1.4344E-07 | -1.0027E-07 | 6.6651E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.742 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.75 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
