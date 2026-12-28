# Wide-angle lens, 7 elements, 2.936 mm, f/1.4

- lens: US10606033B2/table-24
- source: US10606033B2
- example: Table 24, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.936
- f_number: 1.4
- half_field_deg: 87.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 10 aspheric surfaces. The focal length is 2.936 mm at
f/1.4, with a half field of 87.9 degrees.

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
- Half field: 87.8988 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.71267258 | 1.745 | 1.565 / 58 | element 1, asphere |
| 2 | 9.270067826 | 5.806 | air | asphere |
| 3 | -51.85977487 | 3.21 | 1.497 / 81.61 | element 2 |
| 4 | 6.673018801 | 9.752 | air |  |
| 5 | 26.29692654 | 6.976 | 1.518 / 58.96 | element 3 |
| 6 | -12.36279678 | -0.044 | air |  |
| 7 | infinity | 2.199 | air | stop |
| 8 | 10.13972299 | 5.903 | 1.565 / 58 | element 4, asphere |
| 9 | -8.460758726 | 1.188 | air | asphere |
| 10 | -21.33414366 | 1.279 | 1.661 / 20.4 | element 5, asphere |
| 11 | 4.231422687 | 0.821 | air | asphere |
| 12 | 6.517515126 | 6.335 | 1.565 / 58 | element 6, asphere |
| 13 | -4.400108588 | 0.426 | air | asphere |
| 14 | 14.32042164 | 1.72 | 1.661 / 20.4 | element 7, asphere |
| 15 | 8.412891426 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.433933E-06 | 5.609725E-09 | 1.541678E-11 | -9.804783E-14 |
| 2 | 0 | -1.452185E-04 | -1.594589E-07 | 6.636487E-09 | -1.254856E-10 |
| 8 | 0.5111588 | -1.345456E-04 | -8.855242E-06 | 2.397949E-07 | -1.529222E-08 |
| 9 | -13.71205 | -2.389682E-04 | -1.243576E-05 | -4.111459E-07 | 9.407077E-09 |
| 10 | 9.665421 | -7.479551E-04 | -6.626993E-06 | -4.123902E-08 | 1.126886E-08 |
| 11 | -5.113418 | 7.749378E-04 | -4.001418E-05 | 1.461897E-06 | -2.185525E-08 |
| 12 | -8.120128 | 1.084045E-03 | -2.069454E-05 | 1.011778E-07 | 5.51013E-09 |
| 13 | -3.137365 | -1.098578E-04 | 2.236554E-05 | -1.29732E-06 | 2.259613E-08 |
| 14 | -35.50208 | -2.157951E-03 | 4.148424E-05 | -3.273827E-06 | -7.74796E-09 |
| 15 | -18.99907 | -2.728863E-03 | 2.435592E-06 | 6.742245E-07 | -1.989825E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9357 | mm | 0.0117 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.063 | mm | 0.153 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.657 | mm | 0.0933 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.241 | mm | 0.138 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.193 | mm | 0.0735 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.192 | mm | 0.0415 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.866 | mm | 0.0469 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -34.616 | mm | 0.277 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element5` (calculated -5.23773), `f_element7` (calculated -34.896): printed
  element focal length is about 1% off the listed index (high-dispersion n=1.661 element),
  apparently computed at another wavelength.
