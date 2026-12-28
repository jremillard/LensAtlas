# Telephoto lens, 6 elements, 28 mm, f/3

- lens: US11391928B2/embodiment-1
- source: US11391928B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3
- half_field_deg: 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 28 mm at f/3, with a half field of 10.7 degrees.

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
- Half field: 10.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.788 | air | stop |
| 2 | 7.384 | 2.77 | 1.544 / 56 | element 1, asphere |
| 3 | 43.943 | 1.26 | air | asphere |
| 4 | 13.119 | 1.18 | 1.679 / 18.4 | element 2, asphere |
| 5 | 5.731 | 0.536 | air | asphere |
| 6 | 12.116 | 0.55 | 1.544 / 56 | element 3, asphere |
| 7 | 8.571 | 0.437 | air | asphere |
| 8 | 12.931 | 2.4 | 1.544 / 56 | element 4, asphere |
| 9 | 35.658 | 0.507 | air | asphere |
| 10 | 28.33 | 0.933 | 1.686 / 18.4 | element 5, asphere |
| 11 | -79.199 | 0.352 | air | asphere |
| 12 | 4.904 | 0.652 | 1.544 / 56 | element 6, asphere |
| 13 | 3.874 | 12 | air | asphere |
| 14 | infinity | 0.452 | 1.517 / 64.2 |  |
| 15 | infinity | 2.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1667 | 1.1053E-04 | -1.0972E-05 | 2.3642E-06 | -1.6579E-07 | 5.5808E-09 | -6.8205E-11 | 0 |
| 3 | 48.066 | 1.8815E-04 | 6.7186E-05 | -1.4423E-06 | -2.87E-07 | 2.1608E-08 | -4.3755E-10 | 0 |
| 4 | -0.80197 | -4.0939E-03 | 7.0418E-04 | -7.4668E-05 | 4.6082E-06 | -1.4426E-07 | 1.7519E-09 | 0 |
| 5 | -0.057546 | -7.2295E-03 | 1.4902E-03 | -2.0328E-04 | 1.5622E-05 | -5.8566E-07 | 8.3385E-09 | 0 |
| 6 | 0.79152 | -1.1003E-03 | 6.8266E-04 | -1.0768E-04 | 8.1205E-06 | -2.3953E-07 | -1.5293E-09 | 1.4608E-10 |
| 7 | 0.92372 | -4.2017E-05 | -1.4908E-05 | 1.5668E-06 | 5.3741E-08 | -6.2742E-09 | -4.1941E-11 | 0 |
| 8 | 2.4485 | 1.762E-04 | 3.393E-05 | 9.1187E-08 | 2.9928E-08 | 7.289E-09 | -4.1307E-10 | 0 |
| 9 | 50 | 2.0762E-03 | 2.9698E-06 | -1.9543E-05 | 3.9704E-06 | -3.8352E-07 | 1.9478E-08 | -4.129E-10 |
| 10 | 20.106 | 1.9539E-03 | -4.8721E-04 | 6.8228E-05 | -7.4196E-06 | 4.7033E-07 | -1.2257E-08 | 4.8778E-11 |
| 11 | -90 | 2.3151E-03 | -7.1231E-04 | 1.2002E-04 | -1.4928E-05 | 1.13E-06 | -4.3822E-08 | 6.7306E-10 |
| 12 | -6.0373 | -6.5626E-04 | -5.414E-04 | 9.2519E-05 | -1.1883E-05 | 1.0108E-06 | -4.6695E-08 | 8.6656E-10 |
| 13 | -3.951 | -2.293E-03 | -1.6681E-05 | -5.9931E-06 | 1.2851E-06 | -7.1964E-08 | 7.3681E-10 | 2.7203E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.9 | mm | 0.127 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.02 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57 | mm | 0.456 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.98 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 30.52 | mm | 0.244 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -43.65 | mm | 0.349 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.7 deg | 5.4 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
