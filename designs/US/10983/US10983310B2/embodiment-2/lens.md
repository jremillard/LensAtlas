# Miniature camera lens, 6 elements, 3.607 mm, f/2.2

- lens: US10983310B2/embodiment-2
- source: US10983310B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 2.2
- half_field_deg: 39.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.607 mm at f/2.2, with a half field of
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
- Half field: 39.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.85 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.328 | 0.037 | air | 2 in the patent, asphere |
| 4 | 1.416 | 0.521 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 6.963 | 0.132 | air | 4 in the patent, asphere |
| 6 | 1.95 | 0.224 | 1.64 / 60.078 | 5 in the patent, element 3, asphere |
| 7 | 2.304 | 0.356 | air | 6 in the patent, asphere |
| 8 | -4.457 | 0.367 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.296 | 0.376 | air | 8 in the patent, asphere |
| 10 | -0.87 | 0.276 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.157 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.734 | 1.036 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.382 | 0.816 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.7498 | -1.0995E-01 | 5.7768E-02 | -6.8458E-02 | -2.4902E-02 | 4.0694E-02 | 1.1031E-01 | -1.1692E-01 |
| 3 | -2.98 | -1.4446E-01 | 2.015E-01 | -6.7804E-02 | -3.3504E-01 | 1.5972E-01 | 5.9675E-01 | -5.1318E-01 |
| 4 | 0.9812 | -2.4436E-01 | 2.4632E-01 | -2.4365E-01 | -1.3958E-01 | 1.5928E-01 | 1.6552E-01 | -2.3168E-01 |
| 5 | -350 | -1.0707E-01 | -4.8863E-03 | 2.7637E-02 | 2.4629E-02 | -7.4138E-02 | -1.098E-01 | 1.6804E-01 |
| 6 | -3.8106 | -1.904E-01 | 1.6733E-02 | -4.8104E-02 | 2.2853E-02 | 8.7259E-03 | -8.6487E-02 | 1.521E-01 |
| 7 | -0.63766 | -8.8464E-02 | -9.7415E-02 | 4.5676E-02 | 9.4213E-02 | -7.5613E-02 | -1.3688E-01 | 1.3348E-01 |
| 8 | 0 | -1.5353E-01 | 3.482E-02 | -1.2697E-03 | -5.6381E-03 | 4.1203E-02 | 4.562E-02 | -1.083E-01 |
| 9 | 2.8975 | -1.2968E-01 | 4.1744E-02 | 3.3785E-02 | -1.1009E-03 | 1.0027E-02 | 5.6387E-03 | 3.2494E-03 |
| 10 | -4.7902 | -8.587E-02 | -8.0545E-03 | -1.189E-02 | 5.5107E-03 | 6.4157E-04 | -2.6413E-03 | -5.9308E-04 |
| 11 | -3.9722 | 9.9739E-04 | -2.8617E-02 | 2.301E-03 | 2.7219E-03 | 1.1078E-03 | 4.1436E-04 | -2.3348E-04 |
| 12 | -14.048 | -1.0414E-01 | 1.8228E-02 | 1.7949E-04 | -9.7318E-05 | -1.3952E-05 | -8.4879E-06 | 2.0358E-06 |
| 13 | -6.1857 | -4.3178E-02 | 8.7975E-03 | -1.4052E-03 | 7.5803E-05 | -5.6456E-07 | 1.1521E-07 | -2.8789E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.26 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
