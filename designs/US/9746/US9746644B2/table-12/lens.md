# Wide-angle lens, 7 elements, 3.914 mm, f/1.4

- lens: US9746644B2/table-12
- source: US9746644B2
- example: Table 12, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.914
- f_number: 1.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.914 mm at
f/1.4, with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9524 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.05852611 | 3.164 | 1.954 / 32.32 | element 1 |
| 2 | 7.480487937 | 6.439 | air |  |
| 3 | -11.30554588 | 12.282 | 2.001 / 29.13 | element 2 |
| 4 | -17.99057476 | 0.05 | air |  |
| 5 | 18.54440146 | 1.743 | 2.001 / 29.13 | element 3 |
| 6 | 114.1432833 | 5.74 | air |  |
| 7 | infinity | -0.458 | air | stop |
| 8 | 10.85138127 | 7.389 | 1.497 / 81.61 | element 4 |
| 9 | -6.580784396 | 0.05 | air |  |
| 10 | -6.708363658 | 1.032 | 2.003 / 19.32 | element 5 |
| 11 | 21.08430831 | 0.4 | air |  |
| 12 | 48.3293426 | 2.077 | 2.001 / 29.13 | element 6 |
| 13 | -13.02094229 | 1.496 | air |  |
| 14 | 10.95958734 | 6.662 | 2.001 / 29.13 | element 7 |
| 15 | 22.65563895 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.644 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9136 | mm | 0.0157 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.998 | mm | 0.08 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -386.677 | mm | 3.09 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.784 | mm | 0.174 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.573 | mm | 0.0766 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.937 | mm | 0.0395 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.36 | mm | 0.0829 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.392 | mm | 0.131 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -375.61): weak element, very sensitive to index and
  radius rounding; printed value differs from the table's own data.
- **Doubtful value** `f_element5` (calculated -4.98131): element of n=1.65 or 2.003 gives a focal
  length about 1% longer than printed, consistently; the printed value fits an index at 555 nm, not
  the listed one.
