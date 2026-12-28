# Miniature camera lens, 6 elements, 6.54 mm, f/2.41

- lens: US9857563B2/embodiment-6
- source: US9857563B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.54
- f_number: 2.41
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.54 mm at f/2.41, with a half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.629 | air |  |
| 2 | 1.617 | 1.225 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.634 | 0.04 | air | asphere |
| 4 | 16.482 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.33 | 0.296 | air | stop, asphere |
| 6 | -10.149 | 0.23 | 1.639 / 23.3 | element 3, asphere |
| 7 | 4.996 | 0.408 | air | asphere |
| 8 | -53.076 | 0.385 | 1.66 / 20.4 | element 4, asphere |
| 9 | -4.283 | 0.04 | air | asphere |
| 10 | -5.481 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | 10.328 | 1.295 | air | asphere |
| 12 | -5.186 | 0.727 | 1.544 / 55.9 | element 6, asphere |
| 13 | -11.435 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14143 | 8.6448E-06 | 3.6125E-03 | -8.1227E-03 | 5.9389E-03 | -2.5663E-03 | 0 | 0 |
| 3 | 47.747 | 3.0752E-02 | -4.1492E-02 | 4.176E-02 | -2.2397E-02 | 5.058E-03 | 0 | 0 |
| 4 | -90 | -2.325E-02 | 8.2028E-02 | -4.0305E-02 | 2.8482E-02 | -1.3852E-02 | 5.0425E-03 | 0 |
| 5 | 6.3794 | -1.1041E-01 | 3.8356E-01 | -7.1609E-01 | 1.4956E+00 | -1.649E+00 | 8.2596E-01 | 0 |
| 6 | -90 | -2.128E-01 | 7.266E-01 | -8.9918E-01 | 7.1062E-01 | -3.0659E-01 | 8.5038E-02 | -6.7921E-03 |
| 7 | -4.441 | -2.0796E-01 | 7.2163E-01 | -9.6176E-01 | 7.249E-01 | -2.3745E-01 | 0 | 0 |
| 8 | 90 | -1.9638E-01 | 1.369E-01 | -1.5208E-01 | -4.9744E-02 | 1.2212E-01 | 0 | 0 |
| 9 | -88.802 | -4.5226E-01 | 9.1611E-01 | -1.3563E+00 | 7.5505E-01 | 4.1733E-01 | -7.3178E-01 | 2.6928E-01 |
| 10 | 22.544 | -3.4703E-01 | 9.1005E-01 | -1.2642E+00 | 5.887E-01 | 5.9167E-01 | -8.3419E-01 | 2.8577E-01 |
| 11 | -13.395 | -8.0218E-02 | 1.6768E-01 | -2.16E-01 | 2.1216E-01 | -1.4676E-01 | 5.678E-02 | -8.9511E-03 |
| 12 | -90 | -9.7259E-02 | 6.7701E-02 | -3.4474E-02 | 1.411E-02 | -3.6534E-03 | 5.0276E-04 | -2.7796E-05 |
| 13 | -35.331 | -4.8007E-02 | -2.8337E-03 | 1.235E-02 | -7.3732E-03 | 2.2076E-03 | -3.3314E-04 | 2.0058E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.54 | mm | 0.0262 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.37 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.04 | mm | 0.0563 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -18.2 | mm | 0.146 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
