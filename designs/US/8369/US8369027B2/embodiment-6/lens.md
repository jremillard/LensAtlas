# Miniature camera lens, 5 elements, 3.19 mm, f/2.6

- lens: US8369027B2/embodiment-6
- source: US8369027B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.6
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.19 mm at f/2.6, with a
half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.43295 | 0.528 | 1.544 / 55.9 | element 1, asphere |
| 2 | -52.7057 | 0.015 | air | asphere |
| 3 | infinity | 0.045 | air | stop |
| 4 | 7.0616 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.49826 | 0.431 | air | asphere |
| 6 | -4.239 | 0.25 | 1.583 / 30.2 | element 3, asphere |
| 7 | 7.4037 | 0.07 | air | asphere |
| 8 | -97.6513 | 0.856 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.5892 | 0.109 | air | asphere |
| 10 | -2.63083 | 0.359 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.86256 | 0.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.475 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.65156 | 2.97823E-01 | -4.16867E-01 | 3.48538E-01 | 1.95057E-01 | -1.21037E+00 | 1.0231E+00 | -1.19755E-01 |
| 2 | -1 | -3.66896E-01 | 1.25277E+00 | -2.70328E+00 | 3.37099E+00 | -3.00849E+00 | 2.67001E+00 | -1.08741E+00 |
| 4 | -1 | -4.25115E-01 | 1.89048E+00 | -3.84059E+00 | 4.36247E+00 | 3.15948E-01 | -6.95011E+00 | 6.85884E+00 |
| 5 | -0.565143 | -9.71402E-02 | 2.36557E-01 | 1.40692E+00 | -4.20303E+00 | 4.79622E+00 | -4.58206E-01 | -2.7378E-01 |
| 6 | 12.0307 | -3.07523E-01 | -6.22309E-01 | 4.65506E-01 | 2.40956E+00 | -2.51988E+00 | 6.83238E-01 | 0 |
| 7 | -18.6198 | -4.86429E-01 | 3.93367E-01 | -5.84639E-01 | 1.0006E+00 | -5.58356E-01 | 4.95025E-02 | 0 |
| 8 | -1 | -4.62613E-01 | 9.97127E-01 | -1.21777E+00 | 1.10602E+00 | -6.74293E-01 | 2.26875E-01 | -4.98836E-02 |
| 9 | -3.17859 | -3.52424E-01 | 4.74387E-01 | -4.17172E-01 | 4.17674E-01 | -2.22559E-01 | 2.96937E-02 | 3.66428E-03 |
| 10 | -1 | 2.17224E-02 | 6.80924E-03 | 3.23102E-02 | -4.61157E-02 | 2.96884E-02 | -9.79474E-03 | 1.27148E-03 |
| 11 | -9.19941 | -1.49123E-01 | 1.15992E-01 | -6.89489E-02 | 2.59581E-02 | -5.37592E-03 | 4.53625E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.17 | mm | 0.0494 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.17 | mm | 0.00936 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
