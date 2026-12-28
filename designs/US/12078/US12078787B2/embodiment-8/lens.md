# Telephoto lens, 5 elements, 22.76 mm, f/3.06

- lens: US12078787B2/embodiment-8
- source: US12078787B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.76
- f_number: 3.06
- half_field_deg: 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 22.76 mm at
f/3.06, with a half field of 8.8 degrees.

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
- Half field: 8.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.29 | 1.75 | 1.545 / 56.1 | element 1, asphere |
| 2 | 61.178 | 0.05 | air | asphere |
| 3 | 16.748 | 1.351 | 1.544 / 56 | element 2, asphere |
| 4 | 58.554 | 0.13 | air | asphere |
| 5 | infinity | -0.064 | air | stop |
| 6 | 17.042 | 1.087 | 1.639 / 23.5 | element 3, asphere |
| 7 | 5.62 | 0.71 | air | asphere |
| 8 | infinity | 1.087 | air |  |
| 9 | -3.342 | 1.213 | 1.544 / 56 | element 4, asphere |
| 10 | -3.581 | 0.127 | air | asphere |
| 11 | 14.183 | 1.1 | 1.66 / 20.4 | element 5, asphere |
| 12 | 16.912 | 13 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.38967 | 1.0128E-04 | 3.0904E-05 | -9.9111E-06 | 1.0662E-06 | -5.9582E-08 | 1.6836E-09 |
| 2 | 0 | -6.4581E-04 | 2.8794E-04 | -4.4137E-05 | 2.7463E-06 | -6.3447E-08 | 7.7039E-10 |
| 3 | 0 | -1.0008E-03 | 1.1705E-04 | 3.1314E-05 | -7.3732E-06 | 5.3894E-07 | -1.3878E-08 |
| 4 | 0 | -3.9912E-03 | 1.7678E-03 | -3.4422E-04 | 3.595E-05 | -1.9462E-06 | 4.1653E-08 |
| 6 | 0 | -5.063E-03 | 2.3997E-03 | -5.5264E-04 | 6.5092E-05 | -3.784E-06 | 8.6597E-08 |
| 7 | 0 | -3.7069E-03 | 1.348E-03 | -3.3353E-04 | 4.3475E-05 | -2.701E-06 | 6.3462E-08 |
| 9 | 0 | 2.2329E-03 | 1.2619E-03 | -1.6482E-04 | 1.8702E-05 | -1.3549E-06 | 6.1907E-08 |
| 10 | -1.8754 | -2.7778E-03 | 6.0994E-04 | -3.826E-05 | -3.4376E-07 | 1.1874E-07 | -2.3659E-09 |
| 11 | 0 | -4.0856E-03 | 4.4433E-05 | 5.9328E-05 | -9.6862E-06 | 6.0453E-07 | -1.353E-08 |
| 12 | 0 | -4.2848E-03 | -1.8802E-06 | 6.0294E-05 | -8.6675E-06 | 5.1185E-07 | -1.1243E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.76 | mm | 0.091 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.02 | mm | 0.12 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 42.63 | mm | 0.341 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.63 | mm | 0.109 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 116.33 | mm | 0.931 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 114.78 | mm | 0.918 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
