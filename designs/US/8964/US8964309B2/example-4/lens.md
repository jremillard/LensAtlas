# Miniature camera lens, 5 elements, 3.16 mm

- lens: US8964309B2/example-4
- source: US8964309B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.16 mm.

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
- Field: image heights up to 2.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.624 | 0.44 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -10.854 | 0.04 | air | asphere |
| 4 | -11.704 | 0.29 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.607 | 0.14 | air | asphere |
| 6 | 2.885 | 0.33 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 15.211 | 0.51 | air | asphere |
| 8 | -3.594 | 0.51 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.81 | 0.26 | air | asphere |
| 10 | -4.467 | 0.4 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 0.947 | 0.66 | air | asphere |
| 12 | infinity | 0.26 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.49 | 4.66035E-03 | -6.85006E-02 | 8.45794E-02 | -2.59615E-01 | 0 | 0 |
| 3 | -961.078 | -1.31653E-01 | 3.12074E-01 | -6.87966E-01 | 3.70516E-01 | 0 | 0 |
| 4 | -216.427 | -1.86145E-02 | 4.12857E-01 | -9.29786E-01 | 7.42836E-01 | 0 | 0 |
| 5 | -37.611 | 1.71995E-01 | 1.77317E-02 | -8.71275E-02 | -6.7808E-02 | 1.31241E-01 | 0 |
| 6 | -45.023 | 9.81686E-03 | -1.42942E-01 | 2.61722E-01 | -9.32263E-02 | 0 | 0 |
| 7 | 0.372 | -9.02348E-02 | 7.20877E-03 | -1.39391E-01 | 1.90676E-01 | 0 | 0 |
| 8 | -9.757 | -1.69979E-02 | 1.52627E-02 | -4.65208E-04 | -4.84153E-02 | 2.17603E-02 | 0 |
| 9 | -3.523 | -6.36764E-02 | 8.08352E-02 | 2.37013E-02 | -3.1895E-02 | 5.84446E-03 | 0 |
| 10 | -84.623 | -9.09268E-02 | 3.7217E-02 | -2.20901E-03 | -7.61442E-04 | 2.06833E-05 | 1.11766E-05 |
| 11 | -7.295 | -7.01678E-02 | 2.94371E-02 | -7.66693E-03 | 1.01067E-03 | -5.13183E-05 | -4.53051E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
