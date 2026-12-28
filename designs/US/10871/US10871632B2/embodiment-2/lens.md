# Miniature camera lens, 6 elements, 3.95 mm, f/2

- lens: US10871632B2/embodiment-2
- source: US10871632B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2
- half_field_deg: 41.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.95 mm at f/2, with a half field of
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
| 1 | infinity | -0.104 | air | stop in the patent, stop |
| 2 | 2.729 | 0.186 | 2.1386 / 70 | 1 in the patent, element 1, asphere |
| 3 | 3.54 | 0.084 | air | 2 in the patent, asphere |
| 4 | 3.366 | 0.63 | 1.5097 / 67.79 | 3 in the patent, element 2, asphere |
| 5 | 28.362 | 0.095 | air | 4 in the patent, asphere |
| 6 | 4.998 | 0.212 | 1.6653 / 27.2 | 5 in the patent, element 3, asphere |
| 7 | 2.647 | 0.229 | air | 6 in the patent, asphere |
| 8 | 6.356 | 0.425 | 1.51 / 70 | 7 in the patent, element 4, asphere |
| 9 | -51.71 | 0.52 | air | 8 in the patent, asphere |
| 10 | -3.767 | 0.45 | 1.611 / 58.37 | 9 in the patent, element 5, asphere |
| 11 | -6.19 | 0.092 | air | 10 in the patent, asphere |
| 12 | 1.671 | 0.812 | 2.0996 / 60.58 | 11 in the patent, element 6, asphere |
| 13 | 1.319692 | 0.572 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.569 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.90476 | -2.7612805E-02 | -1.282891E-02 | -1.6332864E-02 | 2.6432192E-02 | -8.03384E-04 | -7.231032E-03 | -1.1273146E-02 |
| 3 | 3.2263 | -2.3929323E-02 | -6.6913479E-02 | 4.3217368E-02 | 1.5972794E-02 | -2.3951848E-02 | -3.0468755E-02 | 9.116564E-03 |
| 4 | 6.86 | 2.2933404E-02 | -4.4655606E-02 | -4.1275136E-02 | 1.9854671E-02 | -9.648719E-03 | 1.3192398E-02 | -5.7289148E-02 |
| 5 | -3719.3 | -5.7832977E-02 | 2.6246777E-02 | -1.3667285E-01 | 5.5068776E-02 | 7.489449E-03 | -1.3073321E-02 | 1.671462E-03 |
| 6 | -5.4684 | -1.4774536E-01 | 2.7852049E-02 | -2.5419012E-02 | -3.2388017E-02 | 8.408051E-02 | -3.3653094E-02 | 9.6259E-04 |
| 7 | -13.706 | -2.0395863E-02 | 4.0115008E-02 | -1.3425293E-01 | 2.0157733E-01 | -1.2303429E-01 | 3.3562017E-02 | -4.157199E-03 |
| 8 | -37.08 | 6.375336E-03 | -1.7525199E-02 | 6.3453065E-02 | -5.6639258E-02 | -2.749758E-03 | 2.539528E-02 | -8.752209E-03 |
| 9 | 626.49 | -2.3904507E-02 | -8.2021996E-02 | 1.2546738E-01 | -9.6369117E-02 | 4.2812234E-02 | -6.529467E-03 | -3.05056E-04 |
| 10 | -75.097 | 1.6912598E-01 | -3.0710886E-01 | 3.8894152E-01 | -4.355491E-01 | 3.0552587E-01 | -1.1650138E-01 | 1.772429E-02 |
| 11 | 4.1029 | -9.7463755E-02 | 2.0958584E-01 | -2.6271192E-01 | 1.7421767E-01 | -6.5279208E-02 | 1.27E-02 | -9.75E-04 |
| 12 | -12.702 | -1.3628917E-01 | 3.084601E-02 | -3.205959E-03 | 4.14496E-05 | 4.15E-05 | 1.48E-06 | -9.66E-07 |
| 13 | -9.9883 | -6.43E-02 | 1.5980458E-02 | -2.678893E-03 | 1.833E-04 | 2.86E-06 | -6.24E-07 | 9.52E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.645 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
- Misprint in the aspheric table: A4 of R11 repeats that of R10. R11 takes the value printed for
  R12; A4 of R12 (−0.0643) is not printed and was solved from its printed arrest point 1.285, which
  also gives its inflexion point 0.545.
