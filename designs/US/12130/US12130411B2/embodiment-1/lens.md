# Miniature camera lens, 6 elements, 4.24 mm, f/1.85

- lens: US12130411B2/embodiment-1
- source: US12130411B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 1.85
- half_field_deg: 42.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.24 mm at f/1.85, with a half field
of 42.76 degrees.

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
- Half field: 42.755 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.664 | air | stop in the patent, stop |
| 2 | 2.226 | 0.648 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -93.674 | 0.06 | air | 2 in the patent, asphere |
| 4 | 4.648 | 0.27 | 1.68 / 18.4 | 3 in the patent, element 2, asphere |
| 5 | 2.517 | 0.509 | air | 4 in the patent, asphere |
| 6 | 75.143 | 0.35 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 12.613 | 0.148 | air | 6 in the patent, asphere |
| 8 | 3.354 | 0.3 | 1.68 / 18.4 | 7 in the patent, element 4, asphere |
| 9 | 2.932 | 0.266 | air | 8 in the patent, asphere |
| 10 | 38.025 | 1.22 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.27 | 0.44 | air | 10 in the patent, asphere |
| 12 | -10.334 | 0.47 | 1.5438 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.459 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.412 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.44757 | 3.0186E-03 | -1.3936E-04 | -2.7618E-03 | 5.8599E-04 | -8.7617E-04 | 0 | 0 |
| 3 | 90 | 2.8481E-02 | -3.5095E-02 | 2.0629E-02 | -9.3657E-03 | 1.5437E-03 | 0 | 0 |
| 4 | 5.1623 | 4.3237E-03 | -1.8513E-02 | 2.4913E-02 | -1.4074E-02 | 5.4946E-03 | 0 | 0 |
| 5 | -2.4898 | -4.4626E-03 | 4.0686E-02 | -9.8225E-02 | 1.663E-01 | -1.3883E-01 | 4.7262E-02 | 0 |
| 6 | 85 | -7.0048E-02 | 2.4054E-01 | -1.0608E+00 | 2.5141E+00 | -3.7299E+00 | 3.3421E+00 | -1.6677E+00 |
| 7 | 67.566 | -2.3893E-01 | 6.0093E-01 | -1.4289E+00 | 2.1794E+00 | -2.2101E+00 | 1.4044E+00 | -5.0758E-01 |
| 8 | -29.467 | -3.0919E-01 | 5.742E-01 | -1.0264E+00 | 1.2258E+00 | -9.778E-01 | 4.8658E-01 | -1.3765E-01 |
| 9 | -20.055 | -2.2389E-01 | 3.379E-01 | -4.7893E-01 | 4.7495E-01 | -3.2712E-01 | 1.5049E-01 | -4.3516E-02 |
| 10 | -81.565 | -8.1579E-02 | 8.3933E-02 | -8.4628E-02 | 6.5508E-02 | -3.6108E-02 | 1.3282E-02 | -3.0172E-03 |
| 11 | -2.3912 | 7.6652E-03 | -4.6636E-02 | 4.7182E-02 | -3.0701E-02 | 1.3675E-02 | -3.7346E-03 | 5.9076E-04 |
| 12 | -9.617 | -5.8862E-02 | 1.1249E-02 | -1.1834E-04 | -1.8618E-04 | 2.4714E-05 | -1.3452E-06 | 2.8021E-08 |
| 13 | -6.5924 | -3.9116E-02 | 9.5725E-03 | -1.6955E-03 | 1.6759E-04 | -8.7835E-06 | 1.7078E-07 | 1.7335E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 3.555E-01 | 0 |
| 7 | 8.0022E-02 | 0 |
| 8 | 1.9444E-02 | -1.0417E-03 |
| 9 | 7.1511E-03 | -5.1175E-04 |
| 10 | 3.7885E-04 | -2.0065E-05 |
| 11 | -4.9818E-05 | 1.7365E-06 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.987 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.404 | mm | 0.0672 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.778 | mm | 0.222 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -47.617 | mm | 0.381 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.272 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.309 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.755 deg | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
- The sixth lens has free-form surfaces (Table 3). They are nearly rotationally symmetric and are
  shown with their x-z section (the X^n Y^0 terms). The printed IH 8.000 mm is the full diagonal.
- **Doubtful value** `f_element2` (calculated -8.50983): printed -8.404 against -8.51 from the
  table; consistent with element focal lengths computed at a green wavelength (about 550 nm) rather
  than with the printed d-line indices.
- **Doubtful value** `f_element4` (calculated -48.1139): printed -47.617 against -48.114 from the
  table; consistent with element focal lengths computed at a green wavelength (about 550 nm) rather
  than with the printed d-line indices.
