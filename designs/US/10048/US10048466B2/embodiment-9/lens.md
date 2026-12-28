# Wide-angle lens, 7 elements, 2.77 mm, f/2.85

- lens: US10048466B2/embodiment-9
- source: US10048466B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.85
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 7 elements with spherical surfaces
only. The focal length is 2.77 mm at f/2.85, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.353 | 1.01 | 1.729 / 54.5 | element 1 |
| 2 | 3.449 | 3.02 | air |  |
| 3 | 10.262 | 0.95 | 1.62 / 60.3 | element 2 |
| 4 | 3.377 | 0.952 | air |  |
| 5 | 6.622 | 3.68 | 1.847 / 23.8 | element 3 |
| 6 | 4.897 | 0.25 | air |  |
| 7 | infinity | 0.26 | air | stop |
| 8 | 7.299 | 2.9 | 1.754 / 52.3 | element 4 |
| 9 | -5.273 | 1.48 | air |  |
| 10 | 9.892 | 3.61 | 1.62 / 60.3 | element 5 |
| 11 | -3.449 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -3.448 | 0.6 | 1.847 / 23.8 | element 7 |
| 13 | -9.067 | 0.5 | air |  |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 3.921 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.57 | mm | 0.0686 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1027.03 | mm | 8.22 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.91 | mm | 0.0553 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
