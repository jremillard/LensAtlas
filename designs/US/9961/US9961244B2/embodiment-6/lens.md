# Miniature camera lens, 7 elements, 5.65 mm, f/1.85

- lens: US9961244B2/embodiment-6
- source: US9961244B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: 1.85
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.65 mm at f/1.85, with a half field of 27.9 degrees.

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
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.017 | 0.733 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.872 | 3.471 | air | asphere |
| 3 | -4.524 | 1.858 | 1.65 / 21.5 | element 2, asphere |
| 4 | -5.554 | 0.308 | air | asphere |
| 5 | 4.486 | 2.682 | 1.544 / 55.9 | element 3, asphere |
| 6 | -7.418 | -0.313 | air | asphere |
| 7 | infinity | 1.216 | air | stop |
| 8 | 8.59 | 0.8 | 1.65 / 21.5 | element 4, asphere |
| 9 | 2.339 | 0.253 | air | asphere |
| 10 | 4.236 | 2.232 | 1.544 / 55.9 | element 5, asphere |
| 11 | -30.303 | 1.12 | air | asphere |
| 12 | 5.284 | 0.682 | 1.639 / 23.5 | element 6, asphere |
| 13 | 3.782 | 0.433 | air | asphere |
| 14 | 2.999 | 0.8 | 1.544 / 55.9 | element 7, asphere |
| 15 | 3.417 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.7624 | 9.8994E-05 | 1.7283E-05 | -2.4142E-06 | 1.104E-07 | 0 | 0 |
| 2 | 0.2765 | -7.0533E-04 | -1.0856E-05 | -9.5119E-06 | -1.0021E-07 | 0 | 0 |
| 3 | 0.90903 | -1.3888E-05 | 1.0224E-04 | -5.9078E-06 | 3.2759E-06 | 0 | 0 |
| 4 | -0.47608 | 1.6069E-04 | 5.815E-06 | 5.7601E-06 | 2.2503E-07 | 0 | 0 |
| 5 | -0.53756 | 4.1987E-04 | -7.8327E-05 | 1.2788E-05 | -1.7115E-06 | 0 | 0 |
| 6 | -2.5878 | -3.9565E-04 | 8.957E-05 | -2.8403E-05 | 1.3379E-06 | 0 | 0 |
| 8 | 3.882 | -1.9906E-02 | 3.4579E-03 | -5.7024E-04 | 3.9433E-05 | 0 | 0 |
| 9 | -3.2864 | -5.1073E-03 | 2.3155E-03 | -2.6075E-04 | 1.4222E-05 | 0 | 0 |
| 10 | -3.5622 | -7.9787E-04 | 7.6914E-04 | 1.6727E-04 | -2.1853E-05 | 0 | 0 |
| 11 | 33.595 | -5.8316E-03 | 8.8615E-04 | -3.9289E-05 | 8.195E-06 | 0 | 0 |
| 12 | 2.3987 | -2.4176E-02 | -1.8414E-03 | 2.9275E-04 | -1.056E-04 | 1.8131E-05 | -9.6336E-07 |
| 13 | 0.45894 | -3.7826E-02 | 3.4932E-03 | -8.2686E-04 | 1.5947E-04 | -1.5647E-05 | 6.0943E-07 |
| 14 | -5.4318 | -2.3004E-02 | 7.465E-04 | 8.4957E-04 | -1.5533E-04 | 1.1378E-05 | -3.2688E-07 |
| 15 | -0.60232 | -3.7079E-02 | 3.3858E-03 | 1.0389E-04 | -4.8198E-05 | 3.6992E-06 | -1.0987E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.05 | mm | 0.12 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -129.56 | mm | 1.04 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.58 | mm | 0.0446 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.99 | mm | 0.0559 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -25.31 | mm | 0.202 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 26.89 | mm | 0.215 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
