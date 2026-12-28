# Wide-angle lens, 7 elements, 1.68 mm, f/2.4

- lens: US10241301B2/embodiment-9
- source: US10241301B2
- example: Embodiment 9, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 2.4
- half_field_deg: 74.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing apparatus and electronic device". It has 7 elements with spherical surfaces only.
The focal length is 1.68 mm at f/2.4, with a half field of 74.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.108 | 0.812 | 1.799 / 42.3 | element 1 |
| 2 | 2.657 | 0.788 | air |  |
| 3 | 8.343 | 2.449 | 1.564 / 60.8 | element 2 |
| 4 | 2.58 | 0.718 | air |  |
| 5 | 3.218 | 2.227 | 1.847 / 23.8 | element 3 |
| 6 | 2.363 | 0.35 | air |  |
| 7 | infinity | 0.02 | air | stop |
| 8 | 3.34 | 1.965 | 1.804 / 46.5 | element 4 |
| 9 | -4.757 | 0.442 | air |  |
| 10 | 6.89 | 2.147 | 1.678 / 55.2 | element 5 |
| 11 | -1.669 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -1.669 | 1.039 | 1.847 / 23.8 | element 7 |
| 13 | -4.581 | 0.862 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.847 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.24 | mm | 0.0259 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.82 | mm | 0.0626 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 53.99 | mm | 0.432 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.74 | mm | 0.0219 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
