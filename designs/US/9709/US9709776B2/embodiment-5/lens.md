# Miniature camera lens, 6 elements, 6.91 mm, f/2.6

- lens: US9709776B2/embodiment-5
- source: US9709776B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.91
- f_number: 2.6
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.91 mm at f/2.6, with a half field of 17 degrees.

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
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.464 | air | stop |
| 2 | 2.065 | 1.038 | 1.544 / 56 | element 1, asphere |
| 3 | 117.832 | 0.162 | air | asphere |
| 4 | 11.22 | 0.174 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.191 | 0.48 | air | asphere |
| 6 | -9.505 | 0.314 | 1.639 / 23.5 | element 3, asphere |
| 7 | -13.347 | 0.777 | air | asphere |
| 8 | 58.409 | 0.847 | 1.544 / 56 | element 4, asphere |
| 9 | -8.955 | 1.311 | air | asphere |
| 10 | 28.954 | 0.538 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.336 | 0.136 | air | asphere |
| 12 | 18.159 | 0.671 | 1.66 / 20.4 | element 6, asphere |
| 13 | -69.232 | 0.32 | air | asphere |
| 14 | infinity | 0.224 | 1.517 / 64.2 |  |
| 15 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.066026 | 4.6153E-03 | -1.0131E-03 | 9.068E-03 | -5.8063E-03 | 2.0279E-03 | 0 | 0 |
| 3 | -90 | -6.9674E-03 | 1.2489E-04 | 1.2745E-01 | -1.8417E-01 | 1.1595E-01 | -2.8834E-02 | 0 |
| 4 | 82.722 | -8.4746E-02 | 1.4275E-01 | 7.6595E-02 | -3.0862E-01 | 2.3143E-01 | -6.5222E-02 | 0 |
| 5 | -3.4351 | -4.3567E-02 | 1.8481E-01 | -4.8418E-02 | -7.3777E-02 | 2.7008E-02 | 0 | 0 |
| 6 | 45.463 | -1.3409E-02 | 4.9674E-02 | 8.2393E-02 | -1.2616E-01 | 7.321E-02 | -1.7538E-02 | 0 |
| 7 | 90 | -4.3843E-03 | 3.4562E-02 | 4.3081E-02 | -6.777E-02 | 4.0342E-02 | -8.9785E-03 | 0 |
| 8 | -65.486 | 7.6047E-03 | 1.2283E-02 | -1.7263E-03 | 0 | 0 | 0 | 0 |
| 9 | 12.606 | 7.3818E-04 | 5.4036E-03 | 1.0641E-03 | 0 | 0 | 0 | 0 |
| 10 | 90 | -1.302E-01 | -3.0898E-02 | 4.7912E-02 | -1.8885E-02 | 1.9467E-03 | 7.6725E-04 | -1.712E-04 |
| 11 | -0.31661 | -1.6401E-01 | 2.6925E-02 | 1.9969E-02 | -1.4977E-02 | 4.3077E-03 | -5.7821E-04 | 2.9477E-05 |
| 12 | -42.455 | -4.4497E-02 | 6.2257E-02 | -3.0313E-02 | 7.7447E-03 | -1.129E-03 | 9.4109E-05 | -3.9279E-06 |
| 13 | -90 | -3.2959E-02 | 4.7905E-02 | -2.0905E-02 | 4.5623E-03 | -5.5543E-04 | 3.8858E-05 | -1.5115E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.91 | mm | 0.0276 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.04 | mm | 0.0563 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -53.41 | mm | 0.427 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.33 | mm | 0.115 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.86 | mm | 0.175 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
