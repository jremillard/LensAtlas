# Miniature camera lens, 5 elements, 4.34 mm, f/2.55

- lens: US8514500B2/embodiment-9
- source: US8514500B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: 2.55
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.34 mm at f/2.55, with a half field of
32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.189 | air | stop |
| 2 | 1.58183 | 0.611 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.4447 | 0.161 | air | asphere |
| 4 | -22.8928 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 8.4573 | 0.79 | air | asphere |
| 6 | -0.82646 | 0.385 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.84574 | 0.089 | air | asphere |
| 8 | 2.36039 | 0.588 | 1.65 / 21.4 | element 4, asphere |
| 9 | 1.47103 | 0.246 | air | asphere |
| 10 | 16.331 | 0.658 | 1.544 / 55.9 | element 5, asphere |
| 11 | -18.0466 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.880749 | 1.16319E-02 | -1.11639E-02 | 6.93713E-03 | -1.62292E-01 | 2.47648E-01 | -2.03144E-01 | 2.6968E-02 |
| 3 | -1 | -1.02491E-01 | -4.72969E-02 | -1.57819E-03 | -3.18702E-02 | -1.84716E-03 | 6.34753E-02 | -5.25668E-02 |
| 4 | -1 | -3.44443E-02 | 8.74096E-02 | -4.02577E-02 | -9.7967E-02 | 2.15725E-01 | -9.68095E-02 | 6.11509E-03 |
| 5 | -167.828 | 1.08956E-01 | 4.95734E-02 | 1.17689E-01 | -1.16951E-01 | -1.13455E-01 | 2.84027E-01 | -1.20463E-01 |
| 6 | -3.47566 | -4.01874E-01 | 1.83391E-01 | 1.69089E-01 | 1.21017E-02 | -5.25765E-01 | 6.69946E-01 | -3.10704E-01 |
| 7 | -1.24664 | -3.32395E-02 | -3.98701E-02 | 4.37933E-02 | 7.11457E-02 | -2.38263E-02 | -3.89798E-02 | 1.70098E-02 |
| 8 | -22.8709 | -7.66563E-02 | 3.28273E-02 | -1.13886E-02 | 1.01319E-03 | 1.91759E-04 | -2.29607E-05 | 0 |
| 9 | -9.19283 | -5.95099E-02 | 1.98922E-02 | -6.16864E-03 | 8.28222E-04 | -9.75291E-07 | -7.5197E-06 | 0 |
| 10 | -5.39855 | -3.94108E-03 | 7.62435E-05 | 2.8837E-04 | -1.01778E-05 | -6.18699E-06 | 0 | 0 |
| 11 | -67.1598 | -1.05674E-02 | 3.04736E-03 | -9.55262E-05 | -2.65072E-05 | -7.49131E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.48 | mm | 0.0758 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.04 | mm | 0.0883 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.12 | mm | 0.065 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.86 | mm | 0.127 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
