# Wide-angle lens, 7 elements, 3.773 mm, f/1.2

- lens: US9746644B2/table-4
- source: US9746644B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.773
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.773 mm at
f/1.2, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.9059304 | 10 | 1.702 / 41.15 | element 1 |
| 2 | 11.54781947 | 8.786 | air |  |
| 3 | -25.49434231 | 2.813 | 1.497 / 81.61 | element 2 |
| 4 | 11.28795431 | 3.135 | air |  |
| 5 | 79.75428662 | 24.953 | 2.001 / 29.13 | element 3 |
| 6 | -20.70987422 | 3.682 | air |  |
| 7 | infinity | -1.169 | air | stop |
| 8 | 10.31965728 | 10 | 1.497 / 81.61 | element 4 |
| 9 | -9.486835121 | 0.072 | air |  |
| 10 | -9.486835121 | 2.04 | 2.003 / 19.32 | element 5 |
| 11 | 15.69633821 | 0.915 | air |  |
| 12 | 26.46228192 | 4.02 | 1.85 / 32.27 | element 6 |
| 13 | -15.63539952 | 0.482 | air |  |
| 14 | 12.15684657 | 8.402 | 2.001 / 29.13 | element 7 |
| 15 | 27.87626561 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.592 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7734 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.76 | mm | 0.158 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.317 | mm | 0.123 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.647 | mm | 0.149 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.925 | mm | 0.0954 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.614 | mm | 0.0449 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.024 | mm | 0.0962 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.878 | mm | 0.135 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.66552): element of n=1.65 or 2.003 gives a focal
  length about 1% longer than printed, consistently; the printed value fits an index at 555 nm, not
  the listed one.
