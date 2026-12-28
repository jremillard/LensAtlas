# Camera lens, 9 elements, 16.251 mm, f/1.84

- lens: US10401593B2/example-9
- source: US10401593B2
- example: Example 9, TABLE-US-00022 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.251
- f_number: 1.84
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 16.251 mm at f/1.84, with a half field of
19.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.97009 | 3 | 1.85896 / 22.73 | element 1 |
| 2 | 12.06472 | 2.7 | air |  |
| 3 | infinity | 1.4 | 1.5168 / 64.2 | element 2 |
| 4 | 12.44048 | 5.563 | air |  |
| 5 | 24.28282 | 4.5 | 1.804 / 46.58 | element 3 |
| 6 | -14.45947 | 1.26 | 1.51742 / 52.43 | element 4 |
| 7 | -308.5578 | 8.331 | air |  |
| 8 | infinity | 1.032 | air | stop |
| 9 | 12.14036 | 3.7 | 1.95375 / 32.32 | element 5 |
| 10 | 40.09335 | 0.9 | air |  |
| 11 | infinity | 1 | 1.87614 / 21.19 | element 6 |
| 12 | 10.15102 | 1.8 | air |  |
| 13 | 62.9512 | 5.01 | 1.59522 / 67.73 | element 7 |
| 14 | -8.1 | 1.763 | 2.00069 / 25.46 | element 8 |
| 15 | -15.21517 | 0.1 | air |  |
| 16 | 115.19402 | 2.5 | 2.001 / 29.13 | element 9 |
| 17 | -38.51715 | 5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 9.04 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.251 | mm | 0.065 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
