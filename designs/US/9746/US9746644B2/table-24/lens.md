# Wide-angle lens, 7 elements, 4.285 mm, f/2

- lens: US9746644B2/table-24
- source: US9746644B2
- example: Table 24, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.285
- f_number: 2
- half_field_deg: 89.93
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 4.285 mm at
f/2, with a half field of 89.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9324 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.46574314 | 4.419 | 1.801 / 34.97 | element 1 |
| 2 | 5.930065998 | 4.974 | air |  |
| 3 | -10.03338648 | 1.436 | 1.517 / 52.15 | element 2 |
| 4 | 8.211715891 | 0.963 | air |  |
| 5 | 19.16592746 | 1.46 | 2.001 / 29.13 | element 3 |
| 6 | -20.47782682 | 5.108 | air |  |
| 7 | infinity | -0.17 | air | stop |
| 8 | 22.79714099 | 6.805 | 1.497 / 81.61 | element 4 |
| 9 | -9.570480436 | 0.05 | air |  |
| 10 | 25.65755676 | 2.386 | 1.497 / 81.61 | element 5 |
| 11 | -12.33592322 | 0.702 | air |  |
| 12 | -8.277631083 | 0.44 | 2.003 / 19.32 | element 6 |
| 13 | -17.93796859 | 0.048 | air |  |
| 14 | 14.84627122 | 3.895 | 1.497 / 81.61 | element 7 |
| 15 | -16.98672118 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 6.214 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2852 | mm | 0.0171 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.269 | mm | 0.0742 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.469 | mm | 0.0678 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.014 | mm | 0.0801 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.55 | mm | 0.116 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.081 | mm | 0.137 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.544 | mm | 0.124 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.579 | mm | 0.133 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element6` (calculated -15.6822): element of n=1.65 or 2.003 gives a focal
  length about 1% longer than printed, consistently; the printed value fits an index at 555 nm, not
  the listed one.
