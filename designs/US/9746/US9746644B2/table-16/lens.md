# Wide-angle lens, 7 elements, 3.835 mm, f/1.6

- lens: US9746644B2/table-16
- source: US9746644B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.835
- f_number: 1.6
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 3.835 mm at
f/1.6, with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.952 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.3303477 | 1.567 | 1.801 / 34.97 | element 1 |
| 2 | 7.201526838 | 5.554 | air |  |
| 3 | -14.97872833 | 1.605 | 1.517 / 64.2 | element 2 |
| 4 | 8.900238667 | 1.591 | air |  |
| 5 | 21.49737805 | 15.387 | 2.001 / 29.13 | element 3 |
| 6 | -15.1552055 | 0.958 | air |  |
| 7 | infinity | -0.908 | air | stop |
| 8 | 7.759056776 | 7.244 | 1.497 / 81.61 | element 4 |
| 9 | -6.759201894 | 0.05 | air |  |
| 10 | -6.877606035 | 0.865 | 2.003 / 19.32 | element 5 |
| 11 | 12.63686271 | 0.764 | air |  |
| 12 | infinity | 1.277 | 2.001 / 29.13 | element 6 |
| 13 | -11.578229 | 1.543 | air |  |
| 14 | 10.74721896 | 3.522 | 1.749 / 35.28 | element 7 |
| 15 | -68.76326554 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.698 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8354 | mm | 0.0153 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.346 | mm | 0.0908 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.531 | mm | 0.0842 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.181 | mm | 0.0894 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.694 | mm | 0.0696 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.305 | mm | 0.0344 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.495 | mm | 0.092 | printed | TABLE-US-00016 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.577 | mm | 0.101 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.34395): element of n=1.65 or 2.003 gives a focal
  length about 1% longer than printed, consistently; the printed value fits an index at 555 nm, not
  the listed one.
