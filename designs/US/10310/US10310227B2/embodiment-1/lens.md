# Miniature camera lens, 7 elements, 3.91 mm, f/1.45

- lens: US10310227B2/embodiment-1
- source: US10310227B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.45
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 3.91 mm at f/1.45, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.425 | air | stop |
| 2 | 2.292 | 0.518 | 1.545 / 56 | element 1, asphere |
| 3 | 8.9 | 0.038 | air | asphere |
| 4 | 2.043 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.417 | 0.197 | air | asphere |
| 6 | 3.273 | 0.577 | 1.544 / 55.9 | element 3, asphere |
| 7 | -21.01 | 0 | air | asphere |
| 8 | infinity | 0.342 | air |  |
| 9 | -11.674 | 0.234 | 1.639 / 23.5 | element 4, asphere |
| 10 | -12.328 | 0.411 | air | asphere |
| 11 | 79.917 | 0.738 | 1.544 / 55.9 | element 5, asphere |
| 12 | -2.481 | 0.096 | air | asphere |
| 13 | -931.104 | 0.286 | 1.66 / 20.4 | element 6, asphere |
| 14 | 9.622 | 0.535 | air | asphere |
| 15 | -6.551 | 0.2 | 1.544 / 55.9 | element 7, asphere |
| 16 | 2.087 | 0.2 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.35854 | 5.1575E-03 | 6.4871E-03 | -1.8683E-02 | 2.5124E-02 | -1.7631E-02 | 7.2913E-03 | -1.3189E-03 |
| 3 | -5.511 | 2.1508E-02 | 3.6297E-02 | -1.064E-01 | 1.461E-01 | -1.0465E-01 | 4.1241E-02 | -7.4845E-03 |
| 4 | -0.4065 | -1.2988E-01 | 1.4636E-01 | -2.5864E-01 | 3.0583E-01 | -2.125E-01 | 7.7923E-02 | -1.209E-02 |
| 5 | -0.60886 | -1.537E-01 | 1.5165E-01 | -2.2093E-01 | 2.4133E-01 | -1.6513E-01 | 5.7886E-02 | -7.623E-03 |
| 6 | -6.6255 | 2.752E-02 | 3.163E-02 | -6.1695E-02 | 8.6184E-02 | -6.8464E-02 | 2.8728E-02 | -5.0267E-03 |
| 7 | -57.411 | -3.6842E-02 | -3.8725E-03 | 2.6461E-02 | -4.5138E-02 | 3.8545E-02 | -1.4377E-02 | 1.3712E-03 |
| 9 | -6.0793 | -1.7133E-01 | 4.0713E-02 | -5.4218E-02 | 2.4187E-02 | 3.5417E-02 | -4.277E-02 | 1.2647E-02 |
| 10 | 0.00000000000000068287 | -1.5923E-01 | 3.0777E-02 | -3.9133E-02 | 2.9677E-02 | 1.1181E-02 | -2.5737E-02 | 1.1199E-02 |
| 11 | -46.232 | -5.4638E-02 | 2.2268E-01 | -9.4218E-01 | 2.0805E+00 | -2.9275E+00 | 2.6262E+00 | -1.455E+00 |
| 12 | -10.249 | 3.6768E-02 | -9.9855E-02 | 1.0511E-01 | -1.8564E-01 | 2.3025E-01 | -1.6963E-01 | 7.3047E-02 |
| 13 | -36.614 | 3.2198E-02 | -1.3552E-01 | 6.1593E-02 | -3.9506E-02 | 4.6467E-02 | -2.986E-02 | 9.344E-03 |
| 14 | -5.5111 | -1.3264E-02 | -5.5699E-02 | -6.6244E-03 | 3.3592E-02 | -1.8867E-02 | 4.9872E-03 | -6.9497E-04 |
| 15 | -89.973 | -3.1622E-01 | 2.8626E-01 | -2.558E-01 | 1.6749E-01 | -7.0867E-02 | 1.8942E-02 | -3.0816E-03 |
| 16 | -19.377 | -9.7877E-02 | 4.417E-02 | -1.3858E-02 | 3.1863E-03 | -5.7622E-04 | 7.6899E-05 | -6.741E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -1.3546E-03 | 0 |
| 11 | 4.535E-01 | -6.1259E-02 |
| 12 | -1.7228E-02 | 1.7214E-03 |
| 13 | -1.389E-03 | 7.8685E-05 |
| 14 | 4.8771E-05 | -1.3448E-06 |
| 15 | 2.7755E-04 | -1.0581E-05 |
| 16 | 3.4469E-07 | -8.2312E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.52 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.03 | mm | 0.0642 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -400.68 | mm | 3.21 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.44 | mm | 0.0355 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.43 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
