# Miniature camera lens, 6 elements, 8.22 mm, f/2.06

- lens: US10627603B2/embodiment-8
- source: US10627603B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.22
- f_number: 2.06
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 8.22 mm at f/2.06, with a half field of 19.4 degrees.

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
- Half field: 19.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.74 | air | stop |
| 2 | 3.006 | 1.055 | 1.544 / 55.9 | element 1, asphere |
| 3 | -131.769 | 0.452 | air | asphere |
| 4 | -51.9 | 0.703 | 1.544 / 55.9 | element 2, asphere |
| 5 | -11.025 | 0.1 | air | asphere |
| 6 | 5.968 | 0.451 | 1.688 / 18.7 | element 3, asphere |
| 7 | 2.227 | 1.975 | air | asphere |
| 8 | -20.342 | 0.784 | 1.639 / 23.3 | element 4, asphere |
| 9 | -5.722 | 0.096 | air | asphere |
| 10 | 4.231 | 0.662 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.914 | 0.411 | air | asphere |
| 12 | 5.194 | 0.644 | 1.529 / 45.4 | element 6, asphere |
| 13 | 3.601 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.071587 | -1.0639E-03 | 3.0041E-04 | -2.2761E-05 | -7.963E-06 | 1.7763E-06 | 0 | 0 |
| 3 | 90 | -6.2162E-03 | 4.9691E-03 | -1.6376E-03 | 2.8641E-04 | -2.0146E-05 | 0 | 0 |
| 4 | 64.481 | -8.2423E-03 | 1.5374E-02 | -8.2398E-03 | 2.4579E-03 | -3.7576E-04 | 2.306E-05 | 0 |
| 5 | -58.154 | 2.1409E-02 | -8.3813E-03 | 2.1183E-03 | -8.3672E-04 | 4.1072E-04 | -6.6111E-05 | 0 |
| 6 | -42.362 | 8.1735E-03 | -2.2862E-02 | 1.0876E-02 | -3.0813E-03 | 6.9941E-04 | -8.8291E-05 | 0 |
| 7 | -1.479 | -3.0842E-02 | 5.9605E-03 | -3.8378E-04 | 5.6917E-04 | -1.3496E-04 | 0 | 0 |
| 8 | 78.812 | 9.4731E-03 | 1.535E-04 | -3.1011E-04 | 6.3018E-05 | 6.5525E-06 | 0 | 0 |
| 9 | -0.29866 | -3.8948E-02 | 3.4983E-02 | -1.6358E-02 | 4.5874E-03 | -7.854E-04 | 7.5471E-05 | -2.6966E-06 |
| 10 | -18.545 | -5.9243E-02 | 2.8058E-02 | -1.0815E-02 | 2.1475E-03 | -2.6294E-04 | 1.2524E-05 | 8.3602E-07 |
| 11 | -4.396 | -4.2737E-02 | 1.4699E-02 | -2.1149E-03 | -2.7748E-04 | 1.3618E-04 | -1.7259E-05 | 7.6131E-07 |
| 12 | -0.055517 | -9.0637E-02 | 3.2587E-02 | -6.9886E-03 | 9.3166E-04 | -7.2008E-05 | 2.9486E-06 | -7.1409E-08 |
| 13 | -14.323 | -5.1312E-02 | 1.4986E-02 | -3.3297E-03 | 4.2431E-04 | -3.0609E-05 | 1.9332E-06 | -1.0184E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.22 | mm | 0.0329 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.42 | mm | 0.0434 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.59 | mm | 0.205 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.21 | mm | 0.0977 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.93 | mm | 0.167 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -25.78 | mm | 0.206 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
