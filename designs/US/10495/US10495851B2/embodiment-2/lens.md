# Miniature camera lens, 6 elements, 4.06 mm, f/2.1

- lens: US10495851B2/embodiment-2
- source: US10495851B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.1
- half_field_deg: 36.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.06 mm at f/2.1, with a half field of
36.55 degrees.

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
- Half field: 36.545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.8378 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.2586 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.4635 | 0.632 | 1.5441 / 56.12 | 3 in the patent, element 2, asphere |
| 5 | -17.8314 | 0.417 | air | 4 in the patent, asphere |
| 6 | 14.0623 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 7.2493 | 0.653 | air | 6 in the patent, asphere |
| 8 | -2.8473 | 0.281 | 1.816 / 46.62 | 7 in the patent, element 4, asphere |
| 9 | -2.2252 | 0.03 | air | 8 in the patent, asphere |
| 10 | 7.8321 | 0.67 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -7.6922 | 0.698 | air | 10 in the patent, asphere |
| 12 | -1.8621 | 0.23 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 6.6836 | 0.107 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.1863 | -3.6731E-02 | 2.4295E-02 | -2.6499E-02 | -1.2675E-01 | 2.5681E-01 | -1.964E-01 | 5.8431E-02 |
| 3 | -6.1106 | 2.6132E-03 | 3.0678E-02 | -2.3942E-01 | 3.9087E-01 | -3.4883E-01 | 1.7282E-01 | -3.5224E-02 |
| 4 | -7.809 | 6.8356E-02 | 2.3352E-02 | -1.1034E-01 | 1.6907E-01 | -8.0703E-02 | -1.8096E-02 | 1.9138E-02 |
| 5 | 182.45 | -4.0061E-02 | 1.2149E-02 | 7.8137E-02 | -2.0751E-01 | 3.209E-01 | -2.4412E-01 | 7.1364E-02 |
| 6 | 140.92 | -1.7356E-01 | -1.8573E-03 | 6.7212E-02 | -3.0571E-02 | -8.3598E-03 | 5.0453E-02 | -2.6665E-02 |
| 7 | 7.3934 | -1.4364E-01 | 5.8254E-03 | 2.7417E-02 | 6.0005E-03 | -2.1868E-04 | -2.4659E-03 | 6.5693E-03 |
| 8 | 2.2959 | 7.4735E-02 | -5.9093E-02 | 9.7833E-03 | 3.7851E-03 | -3.4775E-03 | -3.3049E-03 | 2.5722E-03 |
| 9 | -6.8195 | -2.968E-02 | 2.0672E-02 | -5.0645E-03 | -9.5766E-04 | -2.2497E-04 | 1.052E-05 | 8.9992E-06 |
| 10 | -24.357 | -7.3049E-02 | 2.645E-02 | -2.7207E-03 | -7.5249E-04 | 9.2502E-05 | 4.4419E-05 | -1.7057E-05 |
| 11 | 12.02 | -3.7682E-02 | -1.075E-02 | 2.164E-03 | 2.2619E-04 | -7.7304E-05 | 6.7129E-06 | 2.2236E-05 |
| 12 | -3.6307 | -6.988E-02 | 1.173E-03 | 1.0758E-03 | -7.7244E-06 | 8.5141E-06 | 8.6054E-06 | 4.8621E-06 |
| 13 | 2.451 | -5.0859E-02 | 1.0933E-02 | -1.5752E-03 | 4.6913E-05 | 6.4209E-06 | 3.3586E-07 | -1.034E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.545 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
