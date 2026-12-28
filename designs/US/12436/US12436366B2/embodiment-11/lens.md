# Camera lens, 5 elements, 14.88 mm, f/3.15

- lens: US12436366B2/embodiment-11
- source: US12436366B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.88
- f_number: 3.15
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 14.88 mm at f/3.15, with a half field of 13.4 degrees.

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
- Half field: 13.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9 | air | stop |
| 2 | 3.3554 | 1.568 | 1.545 / 56.1 | element 1, asphere |
| 3 | 99.9989 | 0.045 | air | asphere |
| 4 | 9.0592 | 0.476 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.4396 | 0.294 | air | asphere |
| 6 | 3.4254 | 0.558 | 1.587 / 28.3 | element 3, asphere |
| 7 | 2.5847 | 0.56 | air | asphere |
| 8 | infinity | 1.511 | air |  |
| 9 | infinity | -0.27 | air |  |
| 10 | 5.0942 | 0.486 | 1.669 / 19.5 | element 4, asphere |
| 11 | 7.7311 | 0.774 | air | asphere |
| 12 | -20.0938 | 0.416 | 1.544 / 56 | element 5, asphere |
| 13 | -112.5868 | -0.178 | air | asphere |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 5.048 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.4954 | -1.2667838E-03 | -3.6309049E-04 | 5.1369488E-05 | -1.3022868E-05 | 3.4249123E-06 | -1.19369E-06 | 2.1893963E-07 |
| 3 | 50 | -7.1084548E-03 | 1.0079891E-02 | -7.5482877E-03 | 3.9554757E-03 | -1.3069716E-03 | 2.5888116E-04 | -2.813772E-05 |
| 4 | 0 | -2.5392612E-02 | 2.6799543E-02 | -1.9650368E-02 | 9.7114201E-03 | -3.1295599E-03 | 6.2163047E-04 | -6.8503637E-05 |
| 5 | -0.978606 | -4.9448825E-02 | 5.4987774E-02 | -3.9244931E-02 | 1.9584644E-02 | -6.6458716E-03 | 1.3883493E-03 | -1.5101794E-04 |
| 6 | -5.09403 | -5.5229964E-02 | 5.1550634E-02 | -2.8521206E-02 | 1.2020055E-02 | -3.6813239E-03 | 6.8627738E-04 | -5.5607254E-05 |
| 7 | -5.55448 | -1.2640661E-02 | 2.0813983E-02 | -1.1027236E-02 | 5.2750438E-03 | -1.9674115E-03 | 4.5892276E-04 | -4.7882473E-05 |
| 10 | -21.3505 | 8.6704876E-03 | -3.8203589E-03 | 2.7718981E-03 | -7.1560313E-04 | 1.4056691E-04 | -1.9832966E-05 | 1.0423942E-06 |
| 11 | -42.5507 | 1.0513213E-03 | -2.5504605E-04 | 1.0809568E-03 | 1.3174088E-04 | -1.3008638E-04 | 3.3336428E-05 | -3.9448102E-06 |
| 12 | 0 | -2.2128217E-02 | -2.1683081E-04 | 6.8593793E-04 | -2.7760005E-04 | 8.5947605E-05 | -2.5632333E-05 | 2.1912323E-06 |
| 13 | -74.693 | -1.7625442E-02 | -3.8056726E-04 | 8.0799828E-04 | -4.1169722E-04 | 1.1295712E-04 | -2.0985969E-05 | 1.6469828E-06 |

| surface | A18 |
|---|---|
| 2 | -1.7472975E-08 |
| 3 | 1.2919757E-06 |
| 4 | 3.2002444E-06 |
| 5 | 6.0123081E-06 |
| 6 | 0 |
| 7 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.88 | mm | 0.0595 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.33 | mm | 0.0506 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.98 | mm | 0.0718 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.77 | mm | 0.19 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.79 | mm | 0.166 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.03 | mm | 0.36 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
