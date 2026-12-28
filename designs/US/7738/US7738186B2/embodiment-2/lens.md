# Miniature camera lens, 4 elements, 3.48 mm, f/3.2

- lens: US7738186B2/embodiment-2
- source: US7738186B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 3.2
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.48 mm at f/3.2, with
a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.35154 | 0.577 | 1.543 / 56.5 | 1 in the patent, element 1, asphere |
| 3 | -4.0053 | 0.07 | air | 2 in the patent, asphere |
| 4 | -4.2563 | 0.424 | 1.583 / 30.2 | 3 in the patent, element 2, asphere |
| 5 | 3.3154 | 0.52 | air | 4 in the patent, asphere |
| 6 | -2.57121 | 0.49 | 1.543 / 56.5 | 5 in the patent, element 3, asphere |
| 7 | -3.1761 | 0.05 | air | 6 in the patent, asphere |
| 8 | 2.14689 | 0.97 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 1.62106 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 | 9 in the patent |
| 11 | infinity | 0.39 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.380232 | -1.13523E-02 | -1.07252E-01 | 1.74057E-02 | -7.96267E-01 | 0 | 0 | 0 |
| 3 | 0 | -2.63415E-01 | -3.23118E-01 | -4.47433E-01 | 1.47164E+00 | 0 | 0 | 0 |
| 4 | 0 | -2.28186E-01 | -2.71303E-01 | -3.48195E-01 | 2.39319E+00 | 0 | 0 | 0 |
| 5 | -9.956 | 1.12339E-01 | -1.60965E-01 | 3.92431E-01 | 0 | 0 | 0 | 0 |
| 6 | -28.3012 | 1.65439E-02 | -3.20743E-01 | 4.72536E-02 | 6.50861E-01 | -1.38987E+00 | 8.01233E-01 | -4.80765E-02 |
| 7 | -1.18242 | -1.73348E-01 | 1.31254E-01 | -6.18286E-02 | -8.80875E-03 | 3.0347E-02 | 1.71781E-02 | -2.17215E-02 |
| 8 | -19.3924 | -2.81918E-01 | 1.28797E-01 | -1.44657E-02 | 6.06841E-03 | -1.35502E-03 | -9.89564E-04 | -4.62849E-04 |
| 9 | -5.15358 | -1.06309E-01 | 3.15016E-02 | -5.98672E-03 | -5.42676E-04 | -3.50963E-05 | 1.97629E-04 | -3.61111E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.76 | mm | 0.278 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.59 | mm | 0.277 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
