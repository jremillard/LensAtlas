# Telephoto lens, 5 elements, 26.12 mm, f/3.25

- lens: US12287458B2/embodiment-1
- source: US12287458B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.12
- f_number: 3.25
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 26.12 mm at f/3.25, with a half field of 11.5
degrees.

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
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.717 | air | stop |
| 2 | 10.512 | 2.77 | 1.544 / 56 | element 1, asphere |
| 3 | -31.143 | 1.434 | air | asphere |
| 4 | 12.847 | 1.201 | 1.679 / 18.4 | element 2, asphere |
| 5 | 4.931 | 0.639 | air | asphere |
| 6 | 33.299 | 1.6 | 1.544 / 56 | element 3, asphere |
| 7 | 15.579 | 0.104 | air | asphere |
| 8 | 24.092 | 1.403 | 1.66 / 20.4 | element 4, asphere |
| 9 | -29.114 | 0.08 | air | asphere |
| 10 | 4.111 | 1.093 | 1.544 / 56 | element 5, asphere |
| 11 | 3.864 | 12 | air | asphere |
| 12 | infinity | 0.452 | 1.517 / 64.2 |  |
| 13 | infinity | 3.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73044 | -9.4144E-05 | -1.9565E-05 | 2.8684E-06 | -2.2662E-07 | 8.6112E-09 | -1.2768E-10 | 0 |
| 3 | 14.137 | 7.5771E-05 | 4.2602E-05 | -4.8406E-07 | -2.7614E-07 | 1.9767E-08 | -4.2288E-10 | 0 |
| 4 | -1.9528 | -4.1687E-03 | 7.0561E-04 | -7.5306E-05 | 4.7163E-06 | -1.5673E-07 | 2.0884E-09 | 0 |
| 5 | 0.29944 | -7.8053E-03 | 1.4521E-03 | -2.0161E-04 | 1.5219E-05 | -5.8729E-07 | 8.1326E-09 | 0 |
| 6 | 27.537 | 6.676E-04 | 6.726E-04 | -1.0739E-04 | 8.346E-06 | -2.4717E-07 | -1.9428E-09 | 1.6827E-10 |
| 7 | -64.51 | 2.2745E-03 | 1.2573E-05 | -2.3728E-05 | 4.1722E-06 | -3.6071E-07 | 1.9111E-08 | -4.6116E-10 |
| 8 | 33.648 | 3.4078E-03 | -5.1455E-04 | 7.467E-05 | -7.5137E-06 | 4.5456E-07 | -1.2072E-08 | 4.7605E-11 |
| 9 | -5.5038 | 2.2606E-03 | -5.9327E-04 | 1.144E-04 | -1.4453E-05 | 1.1178E-06 | -4.6022E-08 | 7.9795E-10 |
| 10 | -2.8623 | -4.6195E-03 | -4.5716E-04 | 9.144E-05 | -1.216E-05 | 1.0459E-06 | -4.765E-08 | 8.1422E-10 |
| 11 | -2.5067 | -4.4431E-03 | -4.2983E-05 | 7.1127E-06 | 8.6461E-07 | -1.0175E-07 | 3.0479E-09 | -1.7423E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.12 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.8 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.55 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -55.61 | mm | 0.445 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.19 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 211.84 | mm | 1.69 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
