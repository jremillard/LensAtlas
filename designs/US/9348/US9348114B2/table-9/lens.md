# Miniature camera lens, 6 elements, 5.453 mm, f/1.8

- lens: US9348114B2/table-9
- source: US9348114B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.453
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.453 mm at
f/1.8, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58787 | air | stop |
| 2 | 2.26771 | 0.803238 | 1.565 / 58 | element 1, asphere |
| 3 | 81.26705 | 0.147756 | air | asphere |
| 4 | 98.33921 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.96217 | 0.238779 | air | asphere |
| 6 | 2.0534 | 0.23 | 1.565 / 58 | element 3, asphere |
| 7 | 1.92926 | 0.893672 | air | asphere |
| 8 | 6.4596 | 0.569352 | 1.573 / 49.7 | element 4, asphere |
| 9 | 10.9472 | 0.676192 | air | asphere |
| 10 | -14.5854 | 0.687274 | 1.565 / 58 | element 5, asphere |
| 11 | -1.6694 | 0.597669 | air | asphere |
| 12 | -4.94874 | 0.23 | 1.556 / 56.5 | element 6, asphere |
| 13 | 2.2021 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.450521 | 5.67247E-03 | 5.78422E-04 | 4.67738E-04 | -5.00953E-05 | 0 | 0 |
| 3 | -48.725365 | -1.13247E-03 | 1.83538E-03 | -2.92108E-04 | -1.02588E-05 | 0 | 0 |
| 4 | 49.761318 | 2.41397E-02 | -7.05648E-03 | 2.02366E-03 | -1.89609E-04 | 0 | 0 |
| 5 | 5.002971 | 8.94641E-03 | 5.97922E-03 | -4.95587E-03 | 1.7443E-03 | 0 | 0 |
| 6 | -6.351272 | -5.64763E-03 | -6.34865E-03 | -4.44705E-04 | 1.1276E-03 | 0 | 0 |
| 7 | -4.129536 | -1.16224E-02 | 9.34168E-04 | -1.54792E-03 | 8.98805E-04 | 0 | 0 |
| 8 | -22.965676 | -9.13135E-03 | 4.23115E-04 | 1.71396E-04 | -5.56859E-05 | 0 | 0 |
| 9 | -42.090107 | -1.75262E-02 | -1.60304E-04 | 4.58855E-05 | 4.24351E-06 | 0 | 0 |
| 10 | 26.470813 | -1.42395E-02 | 1.55908E-04 | -2.77803E-04 | 1.71584E-05 | 4.37066E-06 | 6.01448E-08 |
| 11 | -4.117222 | -1.19845E-02 | 1.958E-03 | 1.77573E-05 | -5.45936E-06 | -8.4924E-07 | -1.90929E-08 |
| 12 | -22.741768 | -2.0441E-03 | -2.84462E-05 | 4.59809E-05 | -2.53949E-06 | -3.88178E-09 | 2.0686E-09 |
| 13 | -12.238399 | -8.90659E-03 | 7.95321E-04 | -9.11028E-05 | 1.11817E-06 | 1.90218E-07 | -4.0944E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4531 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.114 | mm | 0.0329 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.457 | mm | 0.0517 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -170.54 | mm | 1.36 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.286 | mm | 0.21 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.274 | mm | 0.0262 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 3.8183 | mm | 0.0764 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `ih` (calculated 3.91226): the printed height is that without distortion.
