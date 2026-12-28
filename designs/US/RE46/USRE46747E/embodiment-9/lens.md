# Miniature camera lens, 5 elements, 2.38 mm, f/2.6

- lens: USRE46747E/embodiment-9
- source: USRE46747E
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.38
- f_number: 2.6
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.38 mm at f/2.6, with a half field of
35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.91019 | 0.392 | 1.544 / 55.9 | element 1, asphere |
| 2 | 11.3137 | 0.016 | air | asphere |
| 3 | infinity | 0.068 | air | stop |
| 4 | -33.1345 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.46965 | 0.147 | air | asphere |
| 6 | 2.31455 | 0.266 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.1607 | 0.268 | air | asphere |
| 8 | -1.75514 | 0.308 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.39023 | 0.03 | air | asphere |
| 10 | 1.25593 | 0.562 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.87695 | 0.3 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.337216 | -3.62588E-02 | -1.51795E-02 | -8.63759E-01 | -4.00602E-01 | -2.54805E+00 | 6.59349E-01 | 0 |
| 2 | -407.406 | -3.94009E-01 | 6.52326E-01 | -1.62143E+00 | 1.1239E+00 | -4.24483E-01 | -1.61831E-01 | 0 |
| 4 | 0 | -3.32289E-01 | 2.37826E+00 | -1.78763E+00 | -2.1938E+00 | -4.21844E-01 | 2.70834E-01 | 0 |
| 5 | -4.79097 | -1.34179E-01 | 2.46088E+00 | -1.32037E+00 | 2.1561E+00 | -1.72995E-01 | 1.92075E-01 | 0 |
| 6 | -29.143 | -3.65687E-01 | -1.04338E-01 | 7.47909E-01 | -1.82371E+00 | -3.03682E+00 | 5.86777E+00 | -3.70003E+00 |
| 7 | -28.8995 | -1.86869E-01 | -5.11383E-01 | 8.66303E-01 | -5.16631E-01 | -8.70992E-02 | -6.63679E-01 | 0 |
| 8 | -37.7337 | 1.0472E-01 | -1.39831E+00 | 1.57904E+00 | -1.45564E+00 | 1.45266E-01 | 2.30884E-01 | 7.68932E-01 |
| 9 | 0.987418 | 2.2986E-01 | -5.76255E-01 | 9.49921E-02 | 3.75014E-01 | -1.00134E-01 | -3.12969E-01 | 1.88572E-01 |
| 10 | -20.1461 | -3.5714E-01 | 2.08575E-01 | -5.40809E-02 | 1.86384E-03 | 8.92986E-04 | -1.54282E-03 | 1.46481E-03 |
| 11 | -7.79639 | -1.65451E-01 | 9.20261E-02 | -4.21111E-02 | 9.48995E-03 | -3.25113E-03 | 7.90432E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.38 | mm | 0.00952 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.12 | mm | 0.073 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.57 | mm | 0.101 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.19 | mm | 0.0895 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 row are lost; the single value -3.70003 of surfaces 1-6 is read as
  surface 6 (inferred from the ray trace and the other embodiments).
