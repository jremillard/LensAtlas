# Miniature camera lens, 6 elements, 3.717 mm, f/2.03

- lens: US11209623B2/embodiment-3
- source: US11209623B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.717
- f_number: 2.03
- half_field_deg: 40.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.717 mm at f/2.03, with a half field
of 40.94 degrees.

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
- Half field: 40.935 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.358 | 0.249 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.927 | 0.033 | air | 2 in the patent, asphere |
| 4 | 3.432 | 0.629 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -3.707 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.251 | 0.327 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.97 | 0.487 | air | 6 in the patent, asphere |
| 8 | -3.553 | 0.317 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -9.124 | 0.161 | air | 8 in the patent, asphere |
| 10 | -12.97 | 0.538 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.217 | 0.593 | air | 10 in the patent, asphere |
| 12 | -12.875 | 0.335 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.612 | 0.764 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9929 | -6.1326E-02 | -1.5101E-01 | 2.1177E-01 | -6.9095E-02 | -5.751E-01 | 9.1397E-01 | -4.1153E-01 |
| 3 | 0.022274 | -9.0868E-02 | -4.5953E-02 | 3.1267E-03 | -2.2261E-02 | 1.734E-02 | 3.6673E-02 | -3.4456E-02 |
| 4 | 5.6565 | 1.5864E-02 | 5.7846E-02 | -6.3436E-02 | 3.9401E-02 | 1.4392E-02 | -2.9317E-02 | 9.662E-03 |
| 5 | 1.7499 | 6.8473E-03 | -2.1683E-02 | 3.9134E-02 | 9.3555E-03 | 4.0186E-05 | -1.5488E-02 | 1.0809E-02 |
| 6 | 0 | -1.0178E-01 | -4.2883E-02 | 9.6384E-03 | 1.7895E-02 | 5.504E-03 | -1.9164E-02 | 1.3137E-02 |
| 7 | -4.9482 | 5.3888E-03 | -3.9175E-02 | 2.3497E-02 | 1.2937E-02 | -7.8857E-03 | -1.1972E-02 | 7.3454E-03 |
| 8 | -2.4413 | -1.2106E-01 | 5.451E-02 | 1.5823E-03 | -5.4006E-03 | 8.3082E-03 | 1.9793E-02 | -1.6228E-02 |
| 9 | 0 | -2.0007E-01 | 2.1388E-02 | 1.3723E-02 | 3.9518E-04 | 4.0573E-04 | 1.8193E-03 | 1.5692E-03 |
| 10 | 32.495 | -1.0366E-01 | -3.5793E-02 | 2.8468E-02 | 3.0527E-03 | -4.058E-03 | -1.4636E-03 | 6.3724E-04 |
| 11 | -3.1815 | -4.1651E-02 | 2.2634E-02 | -1.7816E-03 | -2.0293E-03 | 4.2767E-04 | 3.408E-04 | -1.2537E-04 |
| 12 | 0 | -3.6709E-02 | 8.2832E-03 | -6.5884E-04 | 3.0545E-05 | -1.41E-06 | -1.1259E-07 | 1.577E-08 |
| 13 | -7.7633 | -3.5115E-02 | 5.7124E-03 | -7.4313E-04 | 3.5297E-05 | -4.1048E-07 | -8.3415E-08 | 1.2101E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.717 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.935 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
