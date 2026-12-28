# Camera lens, 5 elements, 15.79 mm, f/3.52

- lens: US12436366B2/embodiment-5
- source: US12436366B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.79
- f_number: 3.52
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 15.79 mm at f/3.52, with a half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.74 | air |  |
| 2 | 4.0944 | 1.749 | 1.544 / 56 | element 1, asphere |
| 3 | 88.6394 | 0.04 | air | asphere |
| 4 | 16.0217 | 0.82 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.2708 | 0.394 | air | asphere |
| 6 | infinity | -0.114 | air | stop |
| 7 | 9.9458 | 0.63 | 1.566 / 37.4 | element 3, asphere |
| 8 | 17.6958 | 2.011 | air | asphere |
| 9 | -5.5824 | 0.508 | 1.686 / 18.4 | element 4, asphere |
| 10 | -4.7211 | -0.329 | air | asphere |
| 11 | infinity | 0.379 | air |  |
| 12 | 3.7709 | 0.613 | 1.566 / 37.4 | element 5, asphere |
| 13 | 2.7994 | 1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 6.941 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0755036 | -7.1405351E-04 | -7.0575421E-05 | -7.6429104E-06 | 4.6412237E-07 | 0 | 0 | 0 |
| 3 | -54.6865 | 4.166881E-03 | -1.9020717E-03 | 5.6320719E-04 | -6.8563852E-05 | 3.0886233E-06 | 0 | 0 |
| 4 | 36.9458 | -5.6208287E-05 | -1.682797E-03 | 5.2853537E-04 | -6.4150979E-05 | 5.322894E-07 | 1.6261472E-07 | 0 |
| 5 | 2.21267 | -3.1968292E-03 | -2.4107089E-03 | 5.8990793E-04 | -1.980278E-05 | 6.3433262E-06 | -4.2177034E-06 | 0 |
| 7 | 20.8759 | 5.2825209E-03 | -4.9915774E-03 | 1.8191014E-03 | -2.8127121E-04 | 5.3570278E-05 | -8.4396892E-06 | 0 |
| 8 | -90 | 4.4697913E-03 | -3.9413008E-03 | 1.5484682E-03 | -2.873351E-04 | 3.1787092E-05 | -1.122915E-06 | 0 |
| 9 | 1.05878 | 4.5976976E-02 | -3.6297813E-02 | 1.8199858E-02 | -7.0023354E-03 | 1.6779093E-03 | -2.2476721E-04 | 1.2237074E-05 |
| 10 | -2.21504 | 2.9411023E-02 | -2.9247475E-02 | 1.6421771E-02 | -6.5377084E-03 | 1.5562851E-03 | -2.0003449E-04 | 1.0506743E-05 |
| 12 | -12.2355 | -4.7887549E-02 | 2.6896522E-03 | 5.3948464E-03 | -3.158252E-03 | 8.1637201E-04 | -1.0148601E-04 | 4.7338119E-06 |
| 13 | -10.738 | -2.6060979E-02 | 1.6367332E-03 | 1.8552485E-03 | -1.0059486E-03 | 2.4424429E-04 | -2.9873899E-05 | 1.4725256E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.79 | mm | 0.0632 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.83 | mm | 0.0626 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.37 | mm | 0.075 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 38.97 | mm | 0.312 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.97 | mm | 0.288 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -24.87 | mm | 0.199 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
