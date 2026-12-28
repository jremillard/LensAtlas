# Camera lens, 5 elements, 19.79 mm, f/3.48

- lens: US12287458B2/embodiment-7
- source: US12287458B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.79
- f_number: 3.48
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 19.79 mm at f/3.48, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.198 | air | stop |
| 2 | 3.854 | 1.299 | 1.544 / 56 | element 1, asphere |
| 3 | 17.012 | 0.343 | air | asphere |
| 4 | 9.099 | 0.32 | 1.679 / 18.4 | element 2, asphere |
| 5 | 5.911 | 2.872 | air | asphere |
| 6 | -42.967 | 0.476 | 1.66 / 20.4 | element 3, asphere |
| 7 | 20.407 | 2.862 | air | asphere |
| 8 | -74.271 | 1.169 | 1.66 / 20.4 | element 4, asphere |
| 9 | -8.526 | 0.1 | air | asphere |
| 10 | -18.948 | 0.3 | 1.544 / 56 | element 5, asphere |
| 11 | 9.118 | 3 | air | asphere |
| 12 | infinity | 0.439 | 1.517 / 64.2 |  |
| 13 | infinity | 3.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.040757 | 4.8677E-04 | -4.8678E-05 | 2.6177E-05 | -5.9482E-06 | 6.3589E-07 | -3.6204E-08 | 8.4011E-10 |
| 3 | 26.725 | 9.8152E-04 | -2.471E-05 | -1.5036E-05 | -1.6482E-06 | 3.7802E-07 | -2.0957E-08 | -1.4511E-10 |
| 4 | 4.4709 | 1.1128E-04 | 1.0725E-03 | -9.5668E-05 | 8.4339E-06 | -5.9532E-07 | 2.0732E-10 | 1.2007E-09 |
| 5 | 2.9659 | -5.5476E-04 | 1.3699E-03 | -7.5971E-05 | 1.7295E-05 | -8.8552E-07 | -1.2865E-07 | 2.6699E-08 |
| 6 | 49.597 | -4.549E-04 | 2.341E-03 | -1.5082E-04 | -1.7681E-05 | 8.8346E-07 | 3.5648E-07 | -3.7871E-08 |
| 7 | 21.31 | 8.8582E-04 | 2.5819E-03 | -1.468E-04 | -2.6758E-06 | -2.6008E-07 | 8.5237E-08 | -1.8718E-08 |
| 8 | -4.8952 | -6.1421E-03 | 6.5682E-04 | 6.8313E-06 | 2.1139E-06 | -6.7988E-07 | 4.5586E-08 | -1.027E-09 |
| 9 | -0.78738 | -5.8596E-03 | 6.6435E-04 | -2.8926E-05 | -5.335E-06 | 1.7843E-06 | -1.4491E-07 | 3.6176E-09 |
| 10 | -90 | -1.1546E-02 | 1.3686E-03 | -1.8633E-04 | 1.0358E-05 | 1.25E-06 | -1.4841E-07 | 4.0405E-09 |
| 11 | -37.123 | -3.8762E-03 | 3.3728E-05 | 3.2134E-06 | 1.4063E-06 | -7.3063E-08 | -1.4552E-09 | 1.3455E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.79 | mm | 0.0792 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.86 | mm | 0.0709 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.89 | mm | 0.207 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.9 | mm | 0.167 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.49 | mm | 0.116 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.28 | mm | 0.0902 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
