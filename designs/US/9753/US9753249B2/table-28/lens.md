# Camera lens, 7 elements, 7.91 mm, f/1.65

- lens: US9753249B2/table-28
- source: US9753249B2
- example: Table 28, TABLE-US-00028 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.91
- f_number: 1.65
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements with spherical surfaces only. The focal length is
7.91 mm at f/1.65, with a half field of 21.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.838 | 1.88 | 1.689 / 31.1 | element 1 |
| 2 | 4.039 | 1.349 | air |  |
| 3 | 21.717 | 1.386 | 1.804 / 46.6 | element 2 |
| 4 | -33.263 | 0.901 | air |  |
| 5 | infinity | -0.632 | air | stop |
| 6 | 4.816 | 1.806 | 1.835 / 42.7 | element 3 |
| 7 | 4.36 | 1.283 | air |  |
| 8 | -10.279 | 2.766 | 1.772 / 49.6 | element 4 |
| 9 | -5.511 | 0.1 | air |  |
| 10 | 10.374 | 3.7 | 1.804 / 46.6 | element 5 |
| 11 | -5.48 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -5.48 | 3.304 | 1.847 / 23.8 | element 7 |
| 13 | 20.794 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.065 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.91 | mm | 0.0316 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.16 | mm | 0.121 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.53 | mm | 0.132 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 68.79 | mm | 0.55 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.28 | mm | 0.0982 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00028 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
