# Miniature camera lens, 2 elements, 3.47 mm, f/3

- lens: US9019631B2/embodiment-9
- source: US9019631B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 3
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 3.47 mm at f/3, with a half field of
25.9 degrees.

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
- Half field: 25.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.052 | 0.57 | 1.632 / 63.8 | element 1, asphere |
| 2 | 2.924 | 0.136 | air | asphere |
| 3 | infinity | 0.486 | air | stop |
| 4 | -2.544 | 1.625 | 1.65 / 21.4 | element 2, asphere |
| 5 | 19.508 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.56305 | 3.9604E-02 | 4.1865E-02 | -3.1393E-02 | -2.2265E-01 | 2.0295E-01 | 0 |
| 2 | -1 | -4.7115E-02 | 1.0792E-01 | -1.5735E+00 | 2.7079E+00 | 1.3493E+00 | 0 |
| 4 | 9.6443 | -3.2623E-01 | 1.0185E-01 | -3.951E+00 | 1.32E+01 | -3.4344E+01 | 0 |
| 5 | -68.031 | -6.2307E-02 | 4.198E-02 | -5.2385E-02 | 2.8303E-02 | -8.9038E-03 | 1.2188E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
