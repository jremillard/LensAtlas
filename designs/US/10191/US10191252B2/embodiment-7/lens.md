# Miniature camera lens, 7 elements, 2.99 mm, f/2.05

- lens: US10191252B2/embodiment-7
- source: US10191252B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.05
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
system, image capturing apparatus and electronic device". It has 7 elements and 12 aspheric
surfaces. The focal length is 2.99 mm at f/2.05, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.223 | air | stop |
| 2 | 1.162 | 0.398 | 1.545 / 56.1 | element 1, asphere |
| 3 | 1.461 | 0.072 | air | asphere |
| 4 | 1.511 | 0.299 | 1.544 / 56 | element 2, asphere |
| 5 | 3.731 | 0.012 | 1.55 / 43.9 | element 3, asphere |
| 6 | 7.208 | 0.24 | 1.65 / 21.5 | element 4, asphere |
| 7 | 2.462 | 0.216 | air | asphere |
| 8 | 6.034 | 0.349 | 1.544 / 56 | element 5, asphere |
| 9 | 14.276 | 0.232 | air | asphere |
| 10 | infinity | 0.458 | 1.65 / 21.5 | element 6, asphere |
| 11 | 15.178 | 0.035 | air | asphere |
| 12 | 1.209 | 0.421 | 1.584 / 28.2 | element 7, asphere |
| 13 | 1.011 | 0.2 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10692 | -6.4263E-02 | 3.7587E-02 | -4.1138E-01 | 1.036E+00 | -1.64E+00 | 7.3065E-01 | 0 |
| 3 | 1.0232 | -3.4946E-01 | -3.106E-01 | -1.8138E-02 | -8.971E-02 | 9.9679E-01 | -7.0412E-01 | 0 |
| 4 | -6.3796 | -3.8901E-02 | -4.3071E-01 | -5.7115E-01 | 2.2599E+00 | -8.9447E-01 | -2.5513E-01 | 0 |
| 5 | 17.371 | -2.4569E+00 | 1.2967E+01 | -1.6611E+01 | -3.4238E+01 | 8.0844E+01 | -3.3207E+01 | 0 |
| 6 | -90 | -5.2063E-02 | -1.188E+00 | 1.0061E+01 | -3.7367E+01 | 5.9407E+01 | -3.3308E+01 | 0 |
| 7 | -13.736 | 6.6018E-02 | 2.0059E-01 | -1.3743E+00 | 4.0342E+00 | -6.4256E+00 | 5.2883E+00 | 0 |
| 8 | -90 | -5.1016E-02 | -2.3673E-01 | 1.127E+00 | -2.2479E+00 | -3.2244E-01 | 5.1236E+00 | -4.4267E+00 |
| 9 | 20 | 4.789E-03 | -9.9978E-01 | 3.1304E+00 | -5.2221E+00 | 4.4921E+00 | -1.592E+00 | 0 |
| 10 | 0 | 4.4823E-01 | -2.0124E+00 | 4.3972E+00 | -6.9749E+00 | 7.2507E+00 | -4.6258E+00 | 1.3221E+00 |
| 11 | -36.044 | 1.1686E-01 | -6.3146E-01 | 9.6924E-01 | -8.5586E-01 | 4.3659E-01 | -1.186E-01 | 1.3334E-02 |
| 12 | -8.8395 | -3.8559E-01 | -2.6732E-01 | 7.2199E-01 | -5.0297E-01 | 1.6871E-01 | -2.7658E-02 | 1.7045E-03 |
| 13 | -5.0978 | -3.3138E-01 | 1.8762E-01 | -6.4174E-02 | 3.3038E-03 | 4.5075E-03 | -8.5684E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.09 | mm | 0.0567 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.46 | mm | 0.0357 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.93 | mm | 0.151 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.34 | mm | 0.187 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -49.25 | mm | 0.394 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
