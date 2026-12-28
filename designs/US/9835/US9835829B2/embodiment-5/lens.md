# Wide-angle lens, 5 elements, 1.174 mm, f/1.8

- lens: US9835829B2/embodiment-5
- source: US9835829B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.174
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 9 aspheric surfaces. The focal length is 1.174 mm at f/1.8,
with a half field of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.22805 | 7.97905 | 1.565 / 58 | element 1, conic |
| 2 | 6.30816 | 21.79378 | air | asphere |
| 3 | -100.262 | 1.208962 | 1.565 / 58 | element 2, asphere |
| 4 | 10.4778 | 12.54886 | air | asphere |
| 5 | infinity | 0.26643 | air | stop |
| 6 | 4.29722 | 0.829451 | 1.514 / 56.8 | element 3, asphere |
| 7 | 10.76718 | 1.440879 | air | asphere |
| 8 | 3.52308 | 3.112357 | 1.565 / 58 | element 4, asphere |
| 9 | -1.50105 | 0.097704 | air | asphere |
| 10 | -1.21547 | 1.599487 | 1.65 / 21.4 | element 5, asphere |
| 11 | -5.32344 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.432575 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.794138 | 1.38216E-05 | -1.6522E-06 | -3.95917E-09 | 2.09628E-10 | -2.86973E-13 | -3.08344E-15 |
| 3 | -50 | 7.79532E-05 | -1.87356E-07 | 9.86538E-11 | -4.14409E-11 | 1.42065E-12 | -6.591E-15 |
| 4 | 3.124682 | 3.03009E-04 | -2.83718E-05 | 2.28052E-06 | -3.9877E-08 | -3.17951E-12 | 1.25435E-14 |
| 6 | -7.66839 | 6.50228E-03 | -8.72992E-04 | 1.33073E-04 | -1.00686E-05 | 2.30144E-19 | 8.76433E-20 |
| 7 | -49.992715 | -5.32697E-03 | 2.65009E-04 | 9.64475E-05 | -1.19181E-05 | -2.13985E-19 | 4.21422E-19 |
| 8 | -3.526101 | 1.68416E-03 | -4.82435E-04 | 2.14704E-05 | -3.39621E-06 | 1.07881E-18 | -3.94386E-20 |
| 9 | -3.796562 | -7.46776E-04 | -1.44832E-04 | -1.5501E-05 | 1.16646E-06 | -5.92227E-18 | -4.16111E-19 |
| 10 | -3.268786 | 7.25558E-03 | -5.88601E-04 | -2.78615E-05 | 6.32027E-06 | -2.57488E-18 | 5.11577E-19 |
| 11 | -50 | 1.73448E-02 | -2.19366E-04 | -1.32293E-04 | 1.31507E-05 | -3.81495E-18 | 1.03587E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.17413 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.4273 | mm | 0.115 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.6716 | mm | 0.133 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.2889 | mm | 0.106 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.39351 | mm | 0.0191 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.84108 | mm | 0.0227 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
