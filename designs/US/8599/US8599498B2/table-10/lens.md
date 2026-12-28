# Miniature camera lens, 5 elements, 4.95 mm, f/2.9

- lens: US8599498B2/table-10
- source: US8599498B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.9
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 4.95 mm at f/2.9, with a
half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.250868 | 0.765 | 1.535 / 56.3 | element 1, asphere |
| 2 | -89.689579 | 0.07 | air | asphere |
| 3 | 1.623401 | 0.32 | 1.633 / 23.4 | element 2, asphere |
| 4 | 0.893401 | 0.343 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 28.839773 | 1.001 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.876143 | 0.475 | air | asphere |
| 8 | 4.526045 | 0.372 | 1.633 / 23.4 | element 4, asphere |
| 9 | 4.520967 | 0.742 | air | asphere |
| 10 | -2.144538 | 0.823 | 1.535 / 56.3 | element 5, asphere |
| 11 | -17.220438 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.509207 | -7.15633E-03 | -7.05949E-03 | 1.69791E-03 | 2.00151E-04 | -2.43556E-04 | 0 | 0 |
| 2 | -20 | 8.50369E-04 | 6.43076E-03 | -7.49825E-03 | 2.17364E-03 | -2.98561E-04 | 0 | 0 |
| 3 | -0.223879 | -7.49518E-02 | 6.4849E-02 | -4.30727E-02 | 7.58558E-03 | -8.25671E-03 | 0 | 0 |
| 4 | -0.0060999 | -1.5276E-01 | 2.41036E-02 | 1.34888E-02 | -1.58333E-01 | 8.10358E-02 | 0 | 0 |
| 6 | 20 | -7.48082E-03 | -2.19696E-01 | 9.10733E-01 | -1.90132E+00 | 1.53268E+00 | 0 | 0 |
| 7 | -1.30817 | -1.52908E-01 | -2.15067E-02 | 7.12924E-02 | -1.21223E-01 | 3.20878E-02 | 0 | 0 |
| 8 | -58.881 | -1.01018E-01 | -6.24868E-02 | 7.92817E-02 | -1.92772E-02 | -1.68013E-02 | 6.77767E-03 | 0 |
| 9 | 3.49962 | -9.97947E-02 | -3.05221E-02 | 7.18229E-02 | -4.41271E-02 | 1.24205E-02 | -1.34646E-03 | 0 |
| 10 | 0.146211 | -1.3282E-02 | -8.20658E-03 | 7.79055E-03 | -1.37644E-03 | 1.4252E-04 | 5.32309E-05 | 7.98565E-06 |
| 11 | 9.94439 | -5.07063E-02 | 3.33832E-03 | -8.34969E-04 | 2.69938E-04 | -3.75421E-05 | -1.21513E-05 | 3.05664E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 232.57 | mm | 1.86 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
