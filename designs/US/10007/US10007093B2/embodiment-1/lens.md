# Miniature camera lens, 6 elements, 9.44 mm, f/2.8

- lens: US10007093B2/embodiment-1
- source: US10007093B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.44
- f_number: 2.8
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 9.44 mm at f/2.8, with a half field of 42.7 degrees.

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
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.683 | 1.171 | 1.544 / 55.9 | element 1, asphere |
| 2 | 76.158 | 1.218 | air | asphere |
| 3 | infinity | 0.046 | air | stop |
| 4 | 9.578 | 0.5 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.746 | 0.132 | air | asphere |
| 6 | 7.526 | 1.86 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.094 | 0.742 | air | asphere |
| 8 | -10.801 | 0.784 | 1.544 / 55.9 | element 4, asphere |
| 9 | -5.265 | 0.1 | air | asphere |
| 10 | 13.959 | 0.885 | 1.544 / 55.9 | element 5, asphere |
| 11 | 10.916 | 3.187 | air | asphere |
| 12 | -3.274 | 1 | 1.544 / 55.9 | element 6, asphere |
| 13 | -47.649 | 1.269 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.1183 | 2.8409E-04 | 1.0221E-04 | 2.1709E-06 | -6.5548E-08 |
| 2 | 1 | 1.3347E-03 | 1.6206E-04 | 4.6949E-06 | -1.0569E-06 |
| 4 | 11.342 | -1.4997E-02 | 1.3769E-03 | -4.3312E-04 | 2.7077E-05 |
| 5 | -10.601 | -5.0031E-03 | 9.2176E-04 | -2.1303E-04 | 1.6952E-05 |
| 6 | -28.114 | 1.537E-03 | -2.3067E-04 | 1.0385E-05 | -4.0049E-06 |
| 7 | -5.5762 | -1.1534E-02 | -2.7081E-04 | 3.9516E-05 | -1.6379E-06 |
| 8 | 10.565 | -3.8076E-03 | -1.2601E-03 | 2.7059E-05 | 1.0089E-05 |
| 9 | -0.5032 | -1.049E-03 | -5.0131E-04 | -6.483E-05 | 5.0832E-06 |
| 10 | -50 | -9.086E-03 | 5.6779E-04 | -8.0804E-05 | 6.104E-07 |
| 11 | -1 | -9.6714E-03 | 6.0596E-04 | -5.1502E-05 | 1.3937E-06 |
| 12 | -0.2033 | -2.6125E-03 | -1.501E-04 | 1.0041E-05 | -4.8221E-07 |
| 13 | -1 | -2.4677E-03 | 1.7995E-05 | 2.8982E-07 | -1.6015E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.44 | mm | 0.0378 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.48 | mm | 0.244 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.86 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.03 | mm | 0.0562 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -102.59 | mm | 0.821 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
