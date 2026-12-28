# Miniature camera lens, 6 elements, 5.463 mm, f/1.8

- lens: US9348114B2/table-6
- source: US9348114B2
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.463
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.463 mm at
f/1.8, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58892 | air | stop |
| 2 | 2.26766 | 0.818208 | 1.565 / 58 | element 1, asphere |
| 3 | -85.0512 | 0.087337 | air | asphere |
| 4 | 14.82345 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.14373 | 0.246923 | air | asphere |
| 6 | 2.0274 | 0.23 | 1.565 / 54.5 | element 3, asphere |
| 7 | 1.85103 | 0.70132 | air | asphere |
| 8 | 208.9131 | 0.680346 | 1.565 / 58 | element 4, asphere |
| 9 | -10.6126 | 0.732252 | air | asphere |
| 10 | -4.72227 | 0.490607 | 1.565 / 58 | element 5, asphere |
| 11 | -1.71519 | 0.726112 | air | asphere |
| 12 | -10.3079 | 0.323007 | 1.514 / 56.8 | element 6, asphere |
| 13 | 2.33048 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.238629 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.300644 | 3.56068E-03 | 7.67102E-04 | 4.521E-04 | -8.31394E-05 | 0 | 0 |
| 3 | 49.997878 | 1.04317E-03 | 2.76805E-03 | -9.69809E-04 | 1.10005E-04 | 0 | 0 |
| 4 | 32.65165 | 1.05978E-02 | -6.32333E-03 | 3.05757E-03 | -3.91978E-04 | 0 | 0 |
| 5 | 2.787043 | 1.68596E-04 | -3.41451E-03 | 2.05645E-04 | 8.82981E-04 | 0 | 0 |
| 6 | -3.417177 | -2.64794E-02 | 9.24192E-03 | -8.23119E-03 | 2.54254E-03 | 0 | 0 |
| 7 | -4.24191 | 5.53933E-03 | -7.07464E-03 | 6.37612E-04 | 6.28261E-04 | 0 | 0 |
| 8 | 50 | -2.70309E-02 | 1.44237E-03 | -1.00882E-03 | 1.91229E-04 | 0 | 0 |
| 9 | 5.918179 | -2.98285E-02 | -2.09274E-04 | -8.9813E-04 | 2.6112E-05 | 0 | 0 |
| 10 | 3.269456 | -2.68354E-02 | -6.11456E-04 | 6.57434E-04 | -2.8441E-04 | 8.14776E-06 | 1.18153E-05 |
| 11 | -3.252797 | -2.70458E-02 | 2.0107E-03 | 1.73164E-04 | 4.89943E-05 | 7.98782E-06 | -2.42034E-06 |
| 12 | 7.130421 | -2.07298E-03 | 3.39344E-04 | 6.22644E-05 | -4.42564E-06 | -4.16149E-07 | 3.1614E-08 |
| 13 | -9.299637 | -1.19688E-02 | 9.97903E-04 | -1.07959E-04 | 2.76221E-06 | 2.61567E-07 | -1.88465E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4633 | mm | 0.0219 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.932 | mm | 0.0315 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.283 | mm | 0.0503 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -71.165 | mm | 0.569 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.895 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.502 | mm | 0.036 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.666 | mm | 0.0293 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 3.8255 | mm | 0.0765 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `ih` (calculated 3.91533): the printed height is that without distortion.
