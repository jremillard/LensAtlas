# Wide-angle lens, 7 elements, 3.831 mm, f/1.8

- lens: US9746644B2/table-20
- source: US9746644B2
- example: Table 20, TABLE-US-00020 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.831
- f_number: 1.8
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.831 mm at
f/1.8, with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9502 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.05832437 | 1.283 | 1.954 / 32.32 | element 1 |
| 2 | 5.651125581 | 5.194 | air |  |
| 3 | -8.135000056 | 7.458 | 2.001 / 29.13 | element 2 |
| 4 | -13.10085429 | 0.05 | air |  |
| 5 | 16.93276835 | 8.933 | 1.954 / 32.32 | element 3 |
| 6 | -68.44351455 | 1.126 | air |  |
| 7 | infinity | -0.471 | air | stop |
| 8 | 8.551222971 | 6.092 | 1.497 / 81.61 | element 4 |
| 9 | -5.195931855 | 0.049 | air |  |
| 10 | -5.336467194 | 0.775 | 2.003 / 19.32 | element 5 |
| 11 | 15.95246574 | 0.417 | air |  |
| 12 | 64.96933489 | 1.429 | 2.001 / 29.13 | element 6 |
| 13 | -10.4343441 | 1.692 | air |  |
| 14 | 10.30584733 | 2.19 | 1.904 / 31.32 | element 7 |
| 15 | 40.84363142 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.495 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8309 | mm | 0.0153 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.591 | mm | 0.0607 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -86.473 | mm | 0.692 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.918 | mm | 0.119 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.61 | mm | 0.0609 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.012 | mm | 0.0721 | printed | TABLE-US-00020 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.665 | mm | 0.117 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -3.91545): element of n=1.65 or 2.003 gives a focal
  length about 1% longer than printed, consistently; the printed value fits an index at 555 nm, not
  the listed one.
