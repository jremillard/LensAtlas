# Miniature camera lens, 6 elements, 3.794 mm, f/2.13

- lens: US10409038B2/embodiment-3
- source: US10409038B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.794
- f_number: 2.13
- half_field_deg: 38.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.794 mm at f/2.13, with a half field of
38.09 degrees.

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
- Half field: 38.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.637 | 0.23 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.381 | 0.04 | air | 2 in the patent, asphere |
| 4 | 1.254 | 0.995 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -3.29 | 0.383 | air | 4 in the patent, asphere |
| 6 | -1.736 | 0.423 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -6.607 | 0.209 | air | 6 in the patent, asphere |
| 8 | -2.397 | 0.235 | 1.8513 / 40.1 | 7 in the patent, element 4, asphere |
| 9 | -2.472 | 0.03 | air | 8 in the patent, asphere |
| 10 | 9.602 | 0.971 | 1.7738 / 47.17 | 9 in the patent, element 5, asphere |
| 11 | -2.836 | 0.563 | air | 10 in the patent, asphere |
| 12 | -2.113 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 3.559 | 0.161 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -38.415 | 5.9747E-02 | -1.7947E-01 | 8.0071E-02 | 3.4208E-02 | -8.3241E-02 | 1.0325E-01 | -4.8105E-02 |
| 3 | -15.445 | -1.5385E-01 | 2.3067E-02 | 5.331E-02 | 4.1555E-02 | -1.172E-01 | 1.7644E-01 | -8.7786E-02 |
| 4 | -9.8778 | -2.1894E-02 | 2.4481E-02 | -6.4627E-04 | 6.611E-02 | -4.7846E-03 | -6.0916E-02 | 2.6478E-02 |
| 5 | -0.71221 | -7.6307E-02 | 4.5553E-03 | -4.2364E-03 | -2.6781E-02 | 6.8096E-02 | -4.7022E-02 | 9.5615E-03 |
| 6 | -1.6992 | -1.8934E-01 | 1.563E-01 | 5.3118E-02 | -1.2981E-01 | 1.2528E-02 | 7.4333E-02 | -4.645E-02 |
| 7 | -14.75 | -1.6122E-01 | 1.7141E-01 | -4.2886E-02 | -7.1258E-03 | -1.9537E-03 | -3.0989E-03 | 2.2501E-03 |
| 8 | 1.1483 | 4.1312E-02 | -8.5448E-03 | 2.176E-02 | -1.7041E-02 | -4.3703E-03 | 4.1744E-03 | -7.0783E-04 |
| 9 | -5.877 | -1.6063E-03 | 8.9472E-03 | -3.3332E-04 | -7.455E-04 | 1.2092E-03 | 1.2569E-03 | -6.8387E-04 |
| 10 | 21.405 | -6.2607E-02 | 8.703E-03 | -7.8394E-03 | 3.7728E-03 | -1.3407E-04 | 3.4854E-05 | -7.346E-05 |
| 11 | 0.45517 | 9.7163E-03 | -2.2065E-02 | 3.8448E-03 | -1.6143E-05 | -8.637E-05 | -8.9874E-06 | 1.2136E-05 |
| 12 | -3.8191 | -9.7041E-02 | 4.0295E-03 | 2.4527E-03 | 3.7017E-04 | 2.761E-05 | -4.4043E-06 | -4.3532E-06 |
| 13 | -21.785 | -4.8769E-02 | 1.0924E-02 | -1.0641E-03 | -9.4207E-06 | 5.1336E-06 | 5.9719E-07 | -9.8734E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.794 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.09 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
