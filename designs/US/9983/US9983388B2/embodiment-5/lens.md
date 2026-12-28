# Miniature camera lens, 5 elements, 3.884 mm, f/1

- lens: US9983388B2/embodiment-5
- source: US9983388B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.884
- f_number: 1
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.884 mm at
f/1, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.38226368 | 12.984 | 1.565 / 58 | element 1, asphere |
| 2 | 2.998391198 | 22.335 | air | asphere |
| 3 | infinity | -1.66 | air | stop |
| 4 | 6.49544328 | 3.093 | 1.565 / 58 | element 2, asphere |
| 5 | -15.46796309 | 3.346 | air | asphere |
| 6 | 99.53716286 | 0.93 | 1.661 / 20.4 | element 3, asphere |
| 7 | 3.320710846 | 0.237 | air | asphere |
| 8 | 4.266314191 | 3.965 | 1.565 / 58 | element 4, asphere |
| 9 | -5.317921619 | 0.05 | air | asphere |
| 10 | 7.009271613 | 3.185 | 1.565 / 58 | element 5, asphere |
| 11 | 8.541425803 | 0.45 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 0.243 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9889168 | 1.666425E-07 | -8.854554E-08 | -4.56711E-10 | 1.859631E-12 |
| 2 | -0.8300269 | -3.567694E-04 | -6.642581E-06 | -1.333566E-07 | -1.859452E-09 |
| 4 | -0.2027484 | 3.87224E-06 | -8.725164E-07 | 1.981682E-09 | 5.133473E-10 |
| 5 | -5.296646 | 7.06519E-04 | -2.512365E-05 | 6.773139E-07 | -8.093223E-09 |
| 6 | -50 | -3.448654E-03 | 3.146599E-05 | -6.008749E-06 | 3.831177E-07 |
| 7 | -2.961067 | -3.929386E-04 | 6.546139E-05 | -1.932822E-06 | -6.406132E-08 |
| 8 | -4.585496 | 4.084031E-04 | -1.760242E-05 | 8.755692E-06 | -4.187668E-07 |
| 9 | -1.249347 | -3.302934E-04 | 5.352995E-05 | -6.812375E-06 | 4.957019E-07 |
| 10 | -4.241599 | 1.503803E-03 | 5.122319E-05 | -1.195085E-05 | 8.240801E-07 |
| 11 | 1.150565 | -2.48075E-03 | -4.583746E-04 | -2.020556E-05 | 5.698941E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8844 | mm | 0.0155 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.98 | mm | 0.112 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.5 | mm | 0.068 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 39.35 | mm | 0.315 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -5.21722): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 0.9% difference for
  high-dispersion glass).
