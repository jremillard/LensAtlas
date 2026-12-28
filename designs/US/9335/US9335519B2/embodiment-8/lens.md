# Miniature camera lens, 6 elements, 3.41 mm, f/2

- lens: US9335519B2/embodiment-8
- source: US9335519B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.41 mm at
f/2, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.00295 | 0.420497 | 1.607 / 26.6 | element 1, asphere |
| 2 | 1.87533 | 0.511223 | air | asphere |
| 3 | 1.79755 | 0.886934 | 1.64 / 23.3 | element 2, asphere |
| 4 | 1.35544 | 0.05 | air | asphere |
| 5 | 1.40401 | 0.744021 | 1.565 / 58 | element 3, asphere |
| 6 | 7.713 | 0.084074 | air | asphere |
| 7 | infinity | 0.468038 | air | stop |
| 8 | -1.6021 | 0.622474 | 1.565 / 58 | element 4, asphere |
| 9 | -1.3015 | 0.05 | air | asphere |
| 10 | 11.89975 | 1.926079 | 1.565 / 58 | element 5, asphere |
| 11 | -1.56705 | 0.468349 | air | asphere |
| 12 | -1.56671 | 0.237892 | 1.583 / 30.2 | element 6, asphere |
| 13 | 5.34744 | 0.243168 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.286593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.170689 | -1.06093E-03 | 1.12026E-03 | -1.55188E-04 | 2.73449E-05 | 0 | 0 |
| 2 | -0.755935 | -1.64339E-02 | 4.30502E-03 | 3.04585E-04 | -2.52914E-05 | 0 | 0 |
| 3 | -0.31221 | -4.37922E-02 | -6.14891E-03 | 2.12272E-03 | -3.89716E-04 | 0 | 0 |
| 4 | 0.674712 | -5.33095E-02 | 4.69365E-02 | -5.28256E-03 | -2.82012E-02 | 0 | 0 |
| 5 | 0.776053 | -9.94125E-03 | 8.0517E-02 | -1.60339E-02 | -2.07123E-02 | 0 | 0 |
| 6 | 9.136786 | -2.11946E-03 | -2.6013E-02 | 7.12796E-03 | -6.13917E-03 | 0 | 0 |
| 8 | 3.015501 | -4.35593E-02 | -7.14757E-03 | 6.06085E-02 | -4.34538E-02 | -2.85753E-06 | -1.10366E-06 |
| 9 | 0.259765 | 2.48924E-02 | -2.15956E-02 | 3.80214E-02 | -1.25439E-02 | -3.88522E-06 | -7.39802E-06 |
| 10 | -5.869012 | 1.40132E-02 | -1.26884E-03 | 1.25666E-04 | 3.96348E-05 | 0 | 0 |
| 11 | -1.532661 | 8.60179E-03 | -6.39645E-03 | 1.71707E-03 | 1.91249E-04 | -1.93209E-05 | 6.59872E-06 |
| 12 | -0.556401 | 3.44078E-03 | 1.09159E-02 | 1.607E-04 | -1.5908E-04 | 8.76975E-07 | -1.34669E-07 |
| 13 | -21.298168 | -3.46697E-02 | 3.83764E-03 | -2.21808E-04 | -1.1727E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.5765 | mm | 0.0766 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -39.663 | mm | 0.317 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.9139 | mm | 0.0233 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.0252 | mm | 0.0562 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.5842 | mm | 0.0207 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.0524 | mm | 0.0164 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3877 | mm | 0.0478 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.64522): the printed height is that without distortion.
