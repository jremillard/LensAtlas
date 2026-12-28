# Miniature camera lens, 6 elements, 4.362 mm, f/2.2

- lens: US10409035B2/embodiment-3
- source: US10409035B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.362
- f_number: 2.2
- half_field_deg: 41.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.362 mm at f/2.2, with a half field of
41.65 degrees.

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
- Half field: 41.645 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.959 | 0.442 | 1.7335 / 51.78 | 1 in the patent, element 1, asphere |
| 3 | 6.753 | 0.046 | air | 2 in the patent, asphere |
| 4 | 6.928 | 0.27 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.152 | 0.395 | air | 4 in the patent, asphere |
| 6 | -22.108 | 0.718 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.757 | 0.275 | air | 6 in the patent, asphere |
| 8 | -4.043 | 0.335 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -12.644 | 0.355 | air | 8 in the patent, asphere |
| 10 | 3.188 | 0.578 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -10.876 | 0.815 | air | 10 in the patent, asphere |
| 12 | -1.453 | 0.257 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -9.616 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.46266 | 2.6655E-03 | -5.7792E-03 | -1.9195E-02 | 2.5063E-04 | -9.9037E-03 | 4.4483E-03 | -8.2869E-03 |
| 3 | 14.927 | -1.2812E-01 | 9.0096E-02 | -3.5671E-02 | -3.4628E-02 | 7.2237E-03 | 4.4276E-03 | -3.5874E-03 |
| 4 | 31.28 | -1.5479E-01 | 1.908E-01 | -5.5115E-02 | -2.6141E-02 | 6.5369E-03 | 1.0444E-02 | -4.7062E-03 |
| 5 | 5.4778 | -3.2773E-02 | 6.9944E-02 | -2.8243E-02 | 2.0256E-02 | -3.177E-02 | 4.3212E-02 | -2.0859E-02 |
| 6 | 0 | -6.4269E-02 | -1.3865E-02 | -1.5321E-02 | -1.243E-02 | 3.4211E-02 | -1.8669E-02 | 1.8609E-02 |
| 7 | -27.775 | -7.2814E-02 | -1.8553E-02 | 9.974E-03 | 6.3885E-03 | -1.2963E-02 | 9.3866E-03 | -1.1448E-03 |
| 8 | -38.411 | -1.2818E-01 | 7.194E-02 | -1.3554E-02 | -2.2147E-04 | 2.5007E-03 | -1.2908E-03 | 1.0504E-04 |
| 9 | -48.36 | -1.2018E-01 | 5.974E-02 | -1.2841E-03 | -2.1436E-03 | -3.2364E-04 | 1.142E-04 | -1.0209E-06 |
| 10 | -3.4097 | -6.4802E-02 | 3.3466E-03 | -1.7959E-05 | -9.6045E-04 | 5.9244E-04 | -1.9232E-04 | 1.992E-05 |
| 11 | 0 | 3.0921E-02 | -3.0079E-02 | 9.0945E-03 | -1.5824E-03 | 1.6823E-04 | -1.6782E-05 | 1.0989E-06 |
| 12 | -1.7104 | 2.2057E-02 | -1.5703E-02 | 5.8173E-03 | -9.903E-04 | 8.9642E-05 | -4.2316E-06 | 8.3901E-08 |
| 13 | -17.744 | 4.6085E-03 | -8.3262E-03 | 2.6502E-03 | -5.1179E-04 | 5.2723E-05 | -2.6553E-06 | 5.9636E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.362 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.645 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
