# Wide-angle lens, 6 elements, 3.73 mm, f/1.6

- lens: US10539760B2/embodiment-1
- source: US10539760B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 1.6
- half_field_deg: 69.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length
is 3.73 mm at f/1.6, with a half field of 69.9 degrees.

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
- Half field: 69.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.088 | 1.2 | 1.804 / 46.5 | element 1 |
| 2 | 4.463 | 3.503 | air |  |
| 3 | -10.033 | 3.252 | 1.671 / 19.3 | element 2, asphere |
| 4 | 136.986 | 0.096 | air | asphere |
| 5 | 11.841 | 3.821 | 2.001 / 25.5 | element 3 |
| 6 | -11.942 | 0.38 | air |  |
| 7 | infinity | 0.785 | air | stop |
| 8 | -76.923 | 2.145 | 1.534 / 55.9 | element 4, asphere |
| 9 | -3.378 | 0.1 | air | asphere |
| 10 | 9.126 | 1.072 | 1.671 / 19.3 | element 5, asphere |
| 11 | 2.417 | 0.385 | air | asphere |
| 12 | 9.789 | 2.488 | 1.534 / 55.9 | element 6, asphere |
| 13 | -6.71 | 2.686 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.328 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.976 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.4656 | 1.5043E-03 | -2.0863E-05 | 5.6194E-07 | 1.3219E-09 | 9.0575E-21 | 1.4053E-22 |
| 4 | 99 | 2.5891E-03 | 1.2067E-04 | -1.3124E-05 | 8.684E-07 | 9.0576E-21 | 1.4053E-22 |
| 8 | 74.043 | 3.9627E-03 | -2.1505E-04 | 1.9791E-05 | -2.1542E-06 | 4.1685E-21 | -1.8438E-31 |
| 9 | -8.0182 | -4.175E-03 | 3.3188E-04 | -2.649E-05 | -4.1959E-08 | 4.1688E-21 | -1.8438E-31 |
| 10 | 1.0722 | -1.4963E-02 | 5.9341E-04 | -2.1653E-05 | 7.4099E-07 | 4.1688E-21 | 0 |
| 11 | -4.6213 | -1.218E-03 | 4.873E-05 | -1.0213E-05 | -2.144E-07 | 4.1688E-21 | 0 |
| 12 | -13.862 | 6.9472E-03 | 1.4267E-04 | -1.3328E-04 | 1.4507E-05 | -6.1035E-07 | 3.1934E-09 |
| 13 | -0.68163 | 8.389E-05 | 9.1025E-04 | -2.3154E-04 | 3.4275E-05 | -2.2099E-06 | 5.004E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.81 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.46 | mm | 0.0517 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.55 | mm | 0.0524 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.87 | mm | 0.063 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
