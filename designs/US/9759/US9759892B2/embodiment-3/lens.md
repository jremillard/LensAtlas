# Wide-angle lens, 5 elements, 3.64 mm, f/2.23

- lens: US9759892B2/embodiment-3
- source: US9759892B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.23
- half_field_deg: 57.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.64 mm at f/2.23, with a half field of 57.2 degrees.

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
- Half field: 57.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.167 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.113 | 1.61 | air | asphere |
| 3 | -34.854 | 2.381 | 1.633 / 23.4 | element 2, asphere |
| 4 | -31.894 | 0.638 | air | asphere |
| 5 | -60.848 | 0.811 | 1.544 / 55.9 | element 3, asphere |
| 6 | -3.857 | -0.334 | air | asphere |
| 7 | infinity | 2.962 | air | stop |
| 8 | 4.415 | 2.942 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.8 | 0.076 | air | asphere |
| 10 | -2.396 | 0.5 | 1.633 / 23.4 | element 5, asphere |
| 11 | -9.655 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 2.015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -2.2595E-03 | 1.9788E-04 | -5.5565E-06 | 2.4582E-08 | -1.8707E-11 |
| 2 | -0.0090822 | 2.0119E-06 | -7.1324E-04 | 2.0119E-04 | -6.1518E-05 | 4.341E-18 |
| 3 | -53.641 | 5.3448E-03 | -6.0201E-04 | -1.296E-04 | 7.8286E-06 | 0 |
| 4 | -99 | 1.9352E-02 | -9.1191E-04 | -2.7338E-04 | 6.851E-05 | 0 |
| 5 | 1.8101 | 1.5801E-02 | -1.9459E-03 | -1.5932E-04 | 5.7358E-05 | 0 |
| 6 | 0.26604 | -1.4035E-03 | 9.2727E-05 | -2.7524E-04 | 4.3237E-05 | 0 |
| 8 | -0.68369 | -1.1598E-03 | -3.9863E-05 | 8.5417E-06 | -3.3414E-06 | 0 |
| 9 | -0.58869 | 1.091E-03 | 2.1956E-04 | 7.3508E-05 | -5.502E-06 | 0 |
| 10 | -0.55103 | 6.6192E-03 | 5.4373E-04 | -4.9342E-06 | 2.4078E-06 | 0 |
| 11 | -1 | 5.1689E-03 | 3.4214E-05 | -1.5421E-05 | 8.6233E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 452.39 | mm | 3.62 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.53 | mm | 0.0602 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.18 | mm | 0.0414 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A12 row are lost; −1.8707E−11 is read as surface 1 as in embodiments 1 and
  2. The column of the second value is uncertain (taken as surface 2); its effect is negligible on
  any surface.
