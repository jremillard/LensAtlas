# Miniature camera lens, 6 elements, 7.02 mm, f/2.8

- lens: US8335043B2/table-16
- source: US8335043B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.02
- f_number: 2.8
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 6 elements and 10 aspheric surfaces. The focal length is 7.02 mm at f/2.8, with a half field of
37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.04296 | 1 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.383038 | 0.835 | air | asphere |
| 3 | 3.450955 | 0.7 | 1.583 / 30.2 | element 2, asphere |
| 4 | 2.877969 | 0.274 | air | asphere |
| 5 | infinity | -0.061 | air | stop |
| 6 | 12.188173 | 1.232 | 1.514 / 56.8 | element 3, asphere |
| 7 | -3.056951 | 0.1 | air | asphere |
| 8 | 5.116671 | 1.701 | 1.62 / 60.3 | element 4 |
| 9 | -5.674184 | 0.423 | air |  |
| 10 | -3.927837 | 0.8 | 1.634 / 23.8 | element 5, asphere |
| 11 | 10.015949 | 0.348 | air | asphere |
| 12 | 1.342477 | 0.647 | 1.583 / 30.2 | element 6, asphere |
| 13 | 0.744233 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 0.318 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.602433 | -1.63429E-02 | -3.58702E-03 | 3.60635E-04 | -5.95707E-06 | 0 |
| 2 | -1.33095 | -2.07173E-02 | -1.06907E-02 | 2.75208E-03 | -4.4731E-04 | 0 |
| 3 | -2.83683 | -4.67069E-02 | -1.65708E-02 | 2.15112E-03 | 3.23418E-04 | 0 |
| 4 | -2.12343 | -1.8436E-02 | -1.86081E-02 | 7.63394E-03 | -1.23139E-03 | 0 |
| 6 | 46.7689 | 2.53178E-02 | 2.06757E-03 | -1.71021E-03 | 2.66247E-04 | 0 |
| 7 | -0.854369 | 3.27662E-03 | 4.006E-03 | 5.5858E-04 | 3.78255E-04 | 0 |
| 10 | -2.02757 | -1.5774E-03 | 9.85428E-04 | 1.88582E-05 | -3.40924E-05 | 0 |
| 11 | -7.40309 | -2.01794E-03 | -5.03407E-05 | 3.88595E-05 | -1.75675E-05 | 0 |
| 12 | -100.159 | -3.28179E-04 | 1.05626E-03 | -6.89113E-05 | -2.00144E-05 | 5.20859E-07 |
| 13 | -100 | -2.51502E-02 | 4.59625E-03 | -3.32044E-05 | -5.92695E-05 | 4.21744E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.02 | mm | 0.0281 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.88 | mm | 0.135 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -54.03 | mm | 0.432 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.35 | mm | 0.0348 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
