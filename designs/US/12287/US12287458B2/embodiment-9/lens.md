# Telephoto lens, 6 elements, 26.15 mm, f/3.49

- lens: US12287458B2/embodiment-9
- source: US12287458B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.15
- f_number: 3.49
- half_field_deg: 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 10 aspheric surfaces. The focal length is 26.15 mm at f/3.49, with a half field of 8.8
degrees.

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
- Half field: 8.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.417 | 2.35 | 1.697 / 55.5 | element 1 |
| 2 | 13.374 | 0.464 | air |  |
| 3 | infinity | -0.24 | air | stop |
| 4 | 7.148 | 1.35 | 1.614 / 25.6 | element 2, asphere |
| 5 | 4.24 | 0.253 | air | asphere |
| 6 | 6.651 | 1.35 | 1.544 / 56 | element 3, asphere |
| 7 | 141.091 | 0.05 | air | asphere |
| 8 | 8.149 | 0.997 | 1.639 / 23.5 | element 4, asphere |
| 9 | 4.635 | 0.858 | air | asphere |
| 10 | infinity | 0.65 | air |  |
| 11 | -6.33 | 0.861 | 1.669 / 19.5 | element 5, asphere |
| 12 | -4.886 | 0.708 | air | asphere |
| 13 | -17.802 | 0.903 | 1.639 / 23.5 | element 6, asphere |
| 14 | -32.941 | 13 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 2.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.5605E-03 | -2.4263E-05 | 5.3735E-06 | -3.9176E-07 | 9.4156E-09 | 0 |
| 5 | -0.99342 | -3.3089E-04 | -5.9588E-04 | 1.256E-04 | -1.2137E-05 | 5.4092E-07 | -9.3017E-09 |
| 6 | 0 | 1.7106E-03 | -7.2354E-04 | 1.7685E-04 | -2.0905E-05 | 1.2687E-06 | -3.0615E-08 |
| 7 | 0 | 1.2627E-03 | 2.5584E-04 | -5.8162E-05 | 4.0306E-06 | 1.3471E-07 | -1.6326E-08 |
| 8 | 0 | -6.9699E-04 | 2.2764E-04 | -1.0188E-04 | 1.6526E-05 | -1.104E-06 | 2.3267E-08 |
| 9 | 0 | 9.3749E-05 | -5.2125E-04 | 6.6397E-05 | -2.6089E-06 | -9.6783E-08 | 0 |
| 11 | 0 | 6.2685E-03 | -1.4779E-03 | 2.0047E-04 | -1.9009E-05 | 7.5588E-07 | 0 |
| 12 | -6.8443 | -5.8031E-04 | -8.0836E-04 | 1.433E-04 | -1.4427E-05 | 5.88E-07 | 0 |
| 13 | 0 | -4.5096E-04 | -8.8262E-04 | 2.0211E-04 | -2.7243E-05 | 1.8713E-06 | -5.6859E-08 |
| 14 | 0 | -2.9373E-03 | -5.6276E-05 | 2.8111E-05 | -4.648E-06 | 2.9551E-07 | -7.8531E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.15 | mm | 0.105 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 27.28 | mm | 0.218 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.61 | mm | 0.165 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.79 | mm | 0.102 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.92 | mm | 0.151 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 25.83 | mm | 0.207 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -62.1 | mm | 0.497 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
