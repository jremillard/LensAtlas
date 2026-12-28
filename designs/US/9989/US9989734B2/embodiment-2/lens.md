# Miniature camera lens, 4 elements, 2.726 mm, f/1.8

- lens: US9989734B2/embodiment-2
- source: US9989734B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.726
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.726 mm at
f/1.8, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.865870486 | 0.543 | 1.544 / 56.09 | element 1, asphere |
| 3 | 71.71310883 | 0.253 | air | asphere |
| 4 | 16.63354937 | 0.434 | 1.642 / 22.46 | element 2, asphere |
| 5 | 4.161274933 | 0.244 | air | asphere |
| 6 | -1.653130086 | 0.623 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.696831801 | 0.025 | air | asphere |
| 8 | 1.39812464 | 0.418 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.607743242 | 0.363 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.13 |  |
| 11 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5458268 | -4.868153E-02 | 3.068901E-03 | -1.213027E-01 | -3.630126E-01 | 9.81863E-01 | -9.821233E-01 | 0 |
| 3 | 11.05355 | -1.979421E-01 | -1.0388E-01 | -1.321495E-01 | 4.101796E-01 | -4.136062E-01 | 7.958107E-02 | 0 |
| 4 | 0.4886188 | -2.768294E-01 | -8.357252E-02 | -8.522807E-01 | 2.676335E+00 | -2.376063E+00 | 7.367818E-01 | 0 |
| 5 | 11.3095 | -2.649241E-02 | -1.160021E-01 | -2.063213E-01 | 7.060168E-01 | -7.186293E-01 | 2.639884E-01 | 0 |
| 6 | -6.860229 | 2.958671E-01 | -1.06229E+00 | 4.197203E+00 | -1.068009E+01 | 1.568705E+01 | -1.250197E+01 | 4.198524E+00 |
| 7 | -1.638368 | 2.659633E-01 | -1.738986E-01 | -2.048833E+00 | 8.354253E+00 | -1.60506E+01 | 1.793108E+01 | -1.174961E+01 |
| 8 | -25.76237 | 2.563009E-01 | -1.145274E+00 | 2.300333E+00 | -3.044869E+00 | 2.686434E+00 | -1.558627E+00 | 5.715765E-01 |
| 9 | -4.842296 | -1.116697E-01 | 1.563365E-02 | 6.216256E-02 | -1.038014E-01 | 8.169181E-02 | -3.738868E-02 | 1.008997E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 3.704785E-01 | -4.192175E-01 |
| 7 | 4.180885E+00 | -6.21795E-01 |
| 8 | -1.204374E-01 | 1.113151E-02 |
| 9 | -1.49022E-03 | 9.257515E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7262 | mm | 0.0109 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.688 | mm | 0.0695 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.794 | mm | 0.0144 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.421 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -8.76355): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
