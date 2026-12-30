# Miniature camera lens, 6 elements, 4.6 mm, f/2.2

- lens: US9128264B2/embodiment-3
- source: US9128264B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.2
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly
and image capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.6 mm
at f/2.2, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.175 | air | stop |
| 2 | 2.259 | 0.727 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.947 | 0.102 | air | asphere |
| 4 | 88.912 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.133 | 0.715 | air | asphere |
| 6 | -2.883 | 0.888 | 1.583 / 30.2 | element 3, asphere |
| 7 | -1.82 | 0.116 | air | asphere |
| 8 | -1.782 | 0.443 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.334 | 0.222 | air | asphere |
| 10 | 2.268 | 0.473 | 1.633 / 23.4 | element 5, asphere |
| 11 | 1.023 | 0.523 | air | asphere |
| 12 | 48.705 | 0.492 | 1.535 / 55.7 | element 6, asphere |
| 13 | -64.103 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.72192 | -5.3635E-03 | -2.3169E-02 | 1.2546E-02 | -1.83E-02 | -3.1822E-03 | 0 |
| 3 | -52.107 | -4.8807E-02 | -3.3516E-02 | 1.8464E-02 | -1.1795E-02 | 2.1104E-03 | -1.312E-03 |
| 4 | 6.5829 | 4.0929E-03 | -2.3957E-02 | 2.3478E-02 | 7.9705E-03 | -4.9849E-03 | 4.7319E-04 |
| 5 | -10.265 | 5.1954E-02 | -4.2236E-03 | 3.4595E-03 | 9.4064E-03 | -8.4772E-04 | -6.2119E-04 |
| 6 | -8.4833 | -6.2508E-02 | -1.0093E-02 | 1.8456E-03 | -1.6097E-03 | 9.3955E-04 | 0 |
| 7 | 0.16343 | -4.4054E-03 | 9.0358E-04 | 8.8614E-04 | 6.0077E-04 | 3.1473E-04 | 0 |
| 8 | -0.058095 | 4.2933E-03 | 2.752E-03 | 9.7286E-04 | 4.8845E-04 | 2.5762E-04 | 0 |
| 9 | -2.6694 | -1.7682E-02 | -1.7749E-03 | -5.8251E-04 | 4.3308E-04 | 6.7214E-05 | 0 |
| 10 | -25.237 | -4.6076E-02 | 3.4302E-03 | 4.4423E-04 | -6.848E-05 | 4.8582E-06 | 0 |
| 11 | -5.2835 | -4.1182E-02 | 6.7167E-03 | -5.34E-04 | 1.2154E-05 | 1.093E-06 | 0 |
| 12 | -1 | -6.2474E-03 | 1.9342E-03 | -1.1728E-04 | -8.4819E-07 | 0 | 0 |
| 13 | -100 | 3.949E-03 | -2.1368E-04 | -2.3993E-05 | -5.0626E-06 | 2.0601E-06 | -1.58E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.47 | mm | 0.0518 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.24 | mm | 0.0579 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.45 | mm | 0.0276 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 51.81 | mm | 0.414 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
