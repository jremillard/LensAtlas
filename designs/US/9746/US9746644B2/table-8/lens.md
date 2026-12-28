# Wide-angle lens, 7 elements, 4.453 mm, f/1.2

- lens: US9746644B2/table-8
- source: US9746644B2
- example: Table 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.453
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 4.453 mm at
f/1.2, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0009 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.89177021 | 2.636 | 1.723 / 37.99 | element 1 |
| 2 | 8.976606614 | 7.006 | air |  |
| 3 | -18.72051019 | 2.141 | 1.497 / 81.61 | element 2 |
| 4 | 10.64835241 | 1.886 | air |  |
| 5 | 35.05946111 | 20.505 | 2.001 / 29.13 | element 3 |
| 6 | -18.14527415 | 0.218 | air |  |
| 7 | infinity | -0.168 | air | stop |
| 8 | 10.90875419 | 8.895 | 1.497 / 81.61 | element 4 |
| 9 | -10.45844348 | 0.05 | air |  |
| 10 | -10.65150535 | 1.389 | 2.003 / 19.32 | element 5 |
| 11 | 15.21384764 | 0.65 | air |  |
| 12 | 21.17229398 | 3.618 | 1.904 / 31.32 | element 6 |
| 13 | -18.07753423 | 3.401 | air |  |
| 14 | 10.96193363 | 5.584 | 2.001 / 29.13 | element 7 |
| 15 | 17.86340252 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.916 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4527 | mm | 0.0178 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.371 | mm | 0.139 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.304 | mm | 0.106 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.718 | mm | 0.118 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.441 | mm | 0.0995 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.028 | mm | 0.0482 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.222 | mm | 0.0898 | printed | TABLE-US-00008 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 20.036 | mm | 0.16 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.08284): element of n=1.65 or 2.003 gives a focal
  length about 1% longer than printed, consistently; the printed value fits an index at 555 nm, not
  the listed one.
