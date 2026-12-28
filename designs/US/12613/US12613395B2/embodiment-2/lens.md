# Wide-angle lens, 7 elements, 2.59 mm, f/1.85

- lens: US12613395B2/embodiment-2
- source: US12613395B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.59
- f_number: 1.85
- half_field_deg: 75.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
apparatus". It has 7 elements and 12 aspheric surfaces. The focal length is 2.59 mm at f/1.85, with
a half field of 75.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9303 | 0.7 | 1.806 / 40.7 | element 1, asphere |
| 2 | 3.7431 | 3.6 | air | asphere |
| 3 | 27.3955 | 0.7 | 1.619 / 63.9 | element 2, asphere |
| 4 | 3.9251 | 1.976 | air | asphere |
| 5 | 9.9999 | 1.776 | 1.821 / 24.1 | element 3, asphere |
| 6 | -100 | 0.678 | air | asphere |
| 7 | infinity | 0.13 | air | stop |
| 8 | 100 | 3.783 | 1.619 / 63.9 | element 4, asphere |
| 9 | -6.9024 | 0.143 | air | asphere |
| 10 | 8.8744 | 5 | 1.619 / 63.9 | element 5, asphere |
| 11 | -2.1025 | 0.005 | 1.55 / 43.9 | element 6, asphere |
| 12 | -2.0957 | 1.776 | 1.821 / 24.1 | element 7, asphere |
| 13 | -6.1742 | 0.674 | air | asphere |
| 14 | infinity | 0.9 | 1.517 / 64.2 |  |
| 15 | infinity | 3.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.02968 | 8.00167E-04 | -4.39398E-05 | 1.23002E-06 | -1.63984E-08 | 9.03367E-11 |
| 2 | -0.93048 | 1.2815E-03 | 6.31859E-05 | -5.73831E-06 | 4.83682E-08 | 9.32418E-09 |
| 3 | 14.3106 | 2.31269E-03 | -7.58669E-04 | 6.70962E-05 | -2.63361E-06 | 3.93897E-08 |
| 4 | -0.203877 | 8.89687E-03 | -1.30195E-03 | 2.49327E-04 | -3.64936E-05 | 2.70274E-06 |
| 5 | 4.1648 | 4.44233E-03 | 2.70443E-04 | -4.45049E-05 | 2.57216E-06 | 1.17308E-07 |
| 6 | -99 | 8.33503E-03 | 3.85674E-04 | 3.17246E-05 | -1.56E-05 | 1.77182E-06 |
| 8 | 99 | 6.4571E-03 | 5.99776E-05 | -3.05085E-05 | 6.42521E-08 | 1.65156E-07 |
| 9 | -1.1676 | 8.62677E-05 | 4.87066E-05 | 1.56383E-05 | -3.2972E-06 | 1.82946E-07 |
| 10 | 0.510431 | -1.34395E-04 | 1.23328E-04 | -1.00954E-05 | 4.24255E-07 | -1.78285E-08 |
| 11 | -0.952313 | -5.66412E-03 | -2.96659E-03 | 8.62589E-04 | -7.33884E-05 | 2.08225E-06 |
| 12 | -0.915598 | 8.12233E-04 | -9.34998E-04 | 1.26424E-04 | -5.23531E-06 | 5.50658E-08 |
| 13 | -5.57991 | -3.55946E-05 | 5.05777E-05 | -7.72231E-06 | 7.38664E-07 | -2.01227E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.59 | mm | 0.0104 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.49 | mm | 0.0599 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.15 | mm | 0.0892 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.58 | mm | 0.0846 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
