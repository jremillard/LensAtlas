# Wide-angle lens, 5 elements, 2.94 mm, f/2.4

- lens: US9759892B2/embodiment-7
- source: US9759892B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.4
- half_field_deg: 75.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.94 mm at f/2.4, with a half field of 75.7 degrees.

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
- Half field: 75.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -114.479 | 0.642 | 1.544 / 56 | element 1, asphere |
| 2 | 2.521 | 2.22 | air | asphere |
| 3 | -20.391 | 3.2 | 1.607 / 26.6 | element 2, asphere |
| 4 | -18.397 | 0.546 | air | asphere |
| 5 | -60.848 | 0.868 | 1.544 / 56 | element 3, asphere |
| 6 | -4.268 | -0.192 | air | asphere |
| 7 | infinity | 1.904 | air | stop |
| 8 | 4.177 | 3.094 | 1.544 / 56 | element 4, asphere |
| 9 | -2.461 | 0.127 | air | asphere |
| 10 | -1.875 | 0.5 | 1.65 / 21.4 | element 5, asphere |
| 11 | -5.809 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 1.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 2.4287E-03 | -1.8396E-04 | 6.3597E-06 | -7.6481E-08 | -1.8707E-11 |
| 2 | -0.70955 | 9.6538E-03 | -6.5465E-04 | 4.8495E-04 | -4.3345E-05 | 4.443E-18 |
| 3 | 17.753 | -1.1056E-03 | 4.4586E-04 | -1.8231E-04 | -1.1791E-06 | 0 |
| 4 | 33.834 | 1.9291E-02 | 7.0915E-04 | -3.2362E-04 | 1.4124E-04 | 0 |
| 5 | 99 | 1.4446E-02 | 1.4392E-03 | -1.4226E-03 | 4.1314E-04 | 0 |
| 6 | 0.77081 | -4.9645E-03 | 2.7118E-03 | -1.4375E-03 | 3.6249E-04 | 0 |
| 8 | 1.344 | -7.3244E-03 | -3.399E-04 | 4.6931E-05 | -2.1612E-05 | 0 |
| 9 | -0.45266 | 3.4734E-03 | 1.3877E-03 | -2.7835E-04 | 2.7612E-05 | 0 |
| 10 | -0.60359 | 3.0261E-02 | -3.6168E-03 | 2.9862E-04 | 1.5974E-05 | 0 |
| 11 | -0.087986 | 2.2336E-02 | -3.8355E-03 | 3.6214E-04 | -1.3171E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 192.88 | mm | 1.54 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.39 | mm | 0.0671 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00018 or the text next to it |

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
