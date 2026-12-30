# Miniature camera lens, 7 elements, 4.586 mm, f/1.79

- lens: US11181719B2/example-24
- source: US11181719B2
- example: Example 24, TABLE-US-00047 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.586
- f_number: 1.79
- half_field_deg: 38.48
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.586 mm at f/1.79, with a
half field of 38.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.747305824 | 0.6964434 | 1.546 / 56.114 | element 1, asphere |
| 2 | 9.408357314 | 0.025 | air | asphere |
| 3 | 2.976586304 | 0.23 | 1.667 / 20.353 | element 2, asphere |
| 4 | 1.956424017 | 0.3428009 | air | stop, asphere |
| 5 | 16.8676436 | 0.2300239 | 1.667 / 20.353 | element 3, asphere |
| 6 | 16.01257049 | 0.0294424 | air | asphere |
| 7 | 7.314351738 | 0.356959 | 1.546 / 56.114 | element 4, asphere |
| 8 | 17.39191974 | 0.3707783 | air | asphere |
| 9 | 11.56172447 | 0.3608202 | 1.656 / 21.525 | element 5, asphere |
| 10 | 6.918405514 | 0.2917084 | air | asphere |
| 11 | -97.16346173 | 0.5907913 | 1.656 / 21.525 | element 6, asphere |
| 12 | 17.27666898 | 0.0301253 | air | asphere |
| 13 | 1.932241094 | 0.8257708 | 1.546 / 56.114 | element 7, asphere |
| 14 | 1.739016534 | 0.2207138 | air | asphere |
| 15 | infinity | 0.21 | 1.518 / 64.197 |  |
| 16 | infinity | 0.6498919 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3029 | 3.4E-04 | 2.484E-02 | -6.45E-02 | 8.868E-02 | -7.57E-02 | 3.73E-02 | -1.09E-02 |
| 2 | 0.99973 | -3.85E-02 | 5.948E-02 | -6.39E-02 | 5.21E-03 | 5.52E-02 | -6.24E-02 | 2.956E-02 |
| 3 | -1.759 | -5.59E-02 | 7.693E-02 | -8.4E-02 | 9.591E-02 | -7.11E-02 | 3.087E-02 | -2.6E-03 |
| 4 | -0.2233 | -2.2E-02 | -1.53E-02 | 1.3577E-01 | -2.648E-01 | 3.3105E-01 | -2.167E-01 | 5.099E-02 |
| 5 | -0.8179 | -9.2E-03 | -1.03E-02 | -1.607E-01 | 6.3034E-01 | -1.1881E+00 | 1.27457E+00 | -7.449E-01 |
| 6 | -0.0005 | 1.997E-02 | -1.312E-01 | 1.1419E-01 | -1.4E-03 | 6.32E-02 | -1.761E-01 | 1.3356E-01 |
| 7 | -31.717 | 2.656E-02 | -9.35E-02 | -1.04E-02 | 2.126E-01 | -2.049E-01 | 5.41E-02 | 2.004E-02 |
| 8 | -1.0151 | -3.15E-02 | 2.884E-02 | -7.14E-02 | 9.345E-02 | -1.394E-01 | 1.7678E-01 | -1.344E-01 |
| 9 | 0.382 | -1.094E-01 | 3.271E-02 | -8.26E-02 | 2.1377E-01 | -3.162E-01 | 2.4272E-01 | -9.62E-02 |
| 10 | -27.524 | -3.94E-02 | -1.17E-01 | 1.6282E-01 | -1.238E-01 | 5.513E-02 | -1.44E-02 | 2.27E-03 |
| 11 | 23.2031 | 1.8019E-01 | -2.793E-01 | 2.2076E-01 | -1.258E-01 | 4.75E-02 | -1.13E-02 | 1.59E-03 |
| 12 | -49.948 | 3.358E-02 | -3.62E-02 | 9.83E-03 | -1.1E-03 | -1E-04 | 7.6E-05 | -1E-05 |
| 13 | -1.8504 | -2.437E-01 | 1.0759E-01 | -3.1E-02 | 6.61E-03 | -1E-03 | 1E-04 | -6E-06 |
| 14 | -0.8299 | -1.73E-01 | 6.293E-02 | -1.96E-02 | 4.38E-03 | -6E-04 | 5.8E-05 | -3E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.39E-03 | 0 |
| 2 | -5.4E-03 | 0 |
| 3 | -1.2E-03 | 0 |
| 4 | 9.76E-03 | 0 |
| 5 | 1.8468E-01 | 0 |
| 6 | -3.35E-02 | 0 |
| 7 | -9.8E-03 | 0 |
| 8 | 5.241E-02 | -7.6E-03 |
| 9 | 1.564E-02 | 0 |
| 10 | -2E-04 | 0 |
| 11 | -1E-04 | 0 |
| 12 | 6.1E-07 | 0 |
| 13 | 1.5E-07 | 0 |
| 14 | 6.1E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.586 | mm | 0.0183 | printed | TABLE-US-00047 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.808 | mm | 0.0305 | printed | TABLE-US-00047 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.408 | mm | 0.0753 | printed | TABLE-US-00047 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -530.75 | mm | 4.25 | printed | TABLE-US-00047 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.837 | mm | 0.183 | printed | TABLE-US-00047 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -27.105 | mm | 0.217 | printed | TABLE-US-00047 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -22.324 | mm | 0.179 | printed | TABLE-US-00047 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 66.015 | mm | 0.528 | printed | TABLE-US-00047 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.48 deg | 3.728 | mm | 0.0746 | printed | TABLE-US-00047 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `f_element7` (calculated 62.5349): printed 66.015 does not follow from the
  printed element-7 data (62.53 with n=1.546); the patent table or f value is inconsistent.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Index: the patent does not say for which light it is. All 4 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.
