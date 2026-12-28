# Wide-angle lens, 7 elements, 2.518 mm, f/1.4

- lens: US10606033B2/table-29
- source: US10606033B2
- example: Table 29, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.518
- f_number: 1.4
- half_field_deg: 86.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 10 aspheric surfaces. The focal length is 2.518 mm at
f/1.4, with a half field of 86.17 degrees.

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
- Half field: 86.1688 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.46106742 | 2.933 | 1.565 / 58 | element 1, asphere |
| 2 | 7.144136312 | 9.59 | air | asphere |
| 3 | -81.5058405 | 2.459 | 1.497 / 81.61 | element 2 |
| 4 | 8.31193114 | 4.544 | air |  |
| 5 | 49.83082264 | 7.105 | 1.661 / 20.4 | element 3, asphere |
| 6 | -26.29827455 | 7.073 | air | asphere |
| 7 | infinity | -0.758 | air | stop |
| 8 | 7.927292779 | 1.66 | 1.569 / 56.04 | element 4 |
| 9 | -18.94808747 | 2.199 | air |  |
| 10 | -5.084173604 | 0.717 | 1.661 / 20.4 | element 5, asphere |
| 11 | 38.454899 | 0.509 | air | asphere |
| 12 | 9.427076631 | 2.984 | 1.565 / 58 | element 6, asphere |
| 13 | -12.53917791 | 0.05 | air | asphere |
| 14 | 6.654595892 | 5.808 | 1.565 / 58 | element 7, asphere |
| 15 | 33.37864334 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 1.836 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.222275 | -1.090534E-06 | -3.000016E-09 | 4.811053E-12 | -1.919476E-15 |
| 2 | -0.6424766 | -8.505061E-05 | -1.20389E-06 | 1.068873E-08 | -8.819398E-11 |
| 5 | -49.7399 | -1.602406E-04 | 3.128798E-06 | -4.12808E-08 | 8.92512E-10 |
| 6 | 8.158745 | -3.075227E-05 | 5.52774E-06 | -1.018747E-07 | 2.039615E-09 |
| 10 | -7.513252 | -9.229179E-04 | 7.708407E-05 | -2.597611E-06 | -6.247813E-09 |
| 11 | 34.96845 | 9.28606E-04 | 8.410021E-06 | 1.573835E-06 | -7.163839E-08 |
| 12 | -28.51481 | -3.662859E-04 | 1.982948E-05 | 1.257166E-07 | -1.053601E-08 |
| 13 | -3.260594 | -3.185289E-04 | -9.087385E-06 | 2.867497E-07 | -1.264714E-08 |
| 14 | -0.2325107 | -9.173294E-05 | 2.649562E-06 | -8.076566E-09 | -5.504247E-12 |
| 15 | 47.12648 | 1.862068E-03 | 4.399537E-06 | -8.715171E-07 | 7.757432E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.518 | mm | 0.0101 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.705 | mm | 0.118 | printed | TABLE-US-00029 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.006 | mm | 0.12 | printed | TABLE-US-00029 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.817 | mm | 0.215 | printed | TABLE-US-00029 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.018 | mm | 0.0801 | printed | TABLE-US-00029 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.69 | mm | 0.0535 | printed | TABLE-US-00029 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.985 | mm | 0.0799 | printed | TABLE-US-00029 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 13.596 | mm | 0.109 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 27.0464), `f_element5` (calculated -6.74924): printed
  element focal length is about 1% off the listed index (high-dispersion n=1.661 element),
  apparently computed at another wavelength.
