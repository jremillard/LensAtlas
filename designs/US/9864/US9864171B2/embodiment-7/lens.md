# Miniature camera lens, 5 elements, 6.97 mm, f/2.9

- lens: US9864171B2/embodiment-7
- source: US9864171B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.97
- f_number: 2.9
- half_field_deg: 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.97 mm at f/2.9, with a half field of 17.4 degrees.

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
- Half field: 17.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.67 | 1.521 | 1.544 / 55.9 | element 1, asphere |
| 2 | 23.142 | 0.05 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | -97.929 | 0.231 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.161 | 0.286 | air | asphere |
| 6 | 4.917 | 0.8 | 1.535 / 55.7 | element 3, asphere |
| 7 | 5.571 | 0.7 | air | asphere |
| 8 | -57.71 | 0.446 | 1.535 / 55.7 | element 4, asphere |
| 9 | 3.672 | 0.073 | air | asphere |
| 10 | 9.922 | 0.581 | 1.64 / 23.3 | element 5, asphere |
| 11 | -6.796 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.17728 | 3.455E-03 | 1.8041E-03 | 1.4222E-03 | -8.2817E-04 | 5.4115E-04 | 0 | 0 |
| 2 | 13.746 | -9.9364E-02 | 2.232E-01 | -2.1889E-01 | 9.9845E-02 | -1.1133E-02 | -6.6059E-03 | 0 |
| 4 | 90 | -3.1845E-01 | 8.9935E-01 | -1.2877E+00 | 9.8683E-01 | -3.7286E-01 | 4.081E-02 | 0 |
| 5 | 0.27404 | -2.7003E-01 | 9.3668E-01 | -1.4117E+00 | 1.2618E+00 | -4.6116E-01 | 0 | 0 |
| 6 | 9.7444 | -9.3589E-02 | 3.167E-02 | 2.687E-01 | -5.9912E-01 | 6.0909E-01 | -2.3486E-01 | 0 |
| 7 | 22.116 | -5.4735E-02 | 1.1496E-02 | 4.0202E-02 | -9.6527E-02 | 1.1686E-01 | -5.2786E-02 | 0 |
| 8 | 66 | -1.066E-01 | -4.6752E-02 | 6.4191E-02 | -5.3902E-03 | -2.2566E-03 | 5.1144E-04 | -6.9635E-04 |
| 9 | 2.0571 | -1.3321E-01 | 7.5452E-03 | 4.1849E-02 | -2.9766E-02 | 1.0275E-02 | -1.6226E-03 | 4.1355E-05 |
| 10 | -53.61 | -8.2571E-02 | 9.478E-02 | -4.8627E-02 | 1.3062E-02 | -2.0061E-03 | 2.2758E-04 | -3.8893E-05 |
| 11 | -40.373 | -7.1023E-02 | 5.6295E-02 | -2.1425E-02 | 3.8654E-03 | -2.9654E-04 | -1.8472E-05 | -2.4116E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.97 | mm | 0.0279 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 54.89 | mm | 0.439 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.44 | mm | 0.0515 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.39 | mm | 0.0511 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
