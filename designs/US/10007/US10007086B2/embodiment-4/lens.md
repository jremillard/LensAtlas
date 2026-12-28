# Wide-angle lens, 10 elements, 3.79 mm, f/1.65

- lens: US10007086B2/embodiment-4
- source: US10007086B2
- example: Embodiment 4, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 1.65
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 10 elements with spherical surfaces
only. The focal length is 3.79 mm at f/1.65, with a half field of 48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.137 | 0.8 | 1.702 / 41.1 | element 1 |
| 2 | 3.059 | 1.2 | air |  |
| 3 | 14.776 | 0.6 | 1.834 / 37.2 | element 2 |
| 4 | 6.614 | 0.01 | 1.514 / 38.8 | element 3 |
| 5 | 6.621 | 2.66 | 1.959 / 17.5 | element 4 |
| 6 | -21.182 | 0.33 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 14.461 | 1.83 | 1.804 / 46.6 | element 5 |
| 9 | -5.607 | 0.01 | 1.514 / 38.8 | element 6 |
| 10 | -5.599 | 0.6 | 1.959 / 17.5 | element 7 |
| 11 | 12.369 | 0.38 | air |  |
| 12 | -25.462 | 2.29 | 1.804 / 46.6 | element 8 |
| 13 | -5.604 | 0.1 | air |  |
| 14 | 36.801 | 1.53 | 1.804 / 46.6 | element 9 |
| 15 | -14.015 | 0.1 | air |  |
| 16 | 6.143 | 2.44 | 1.678 / 55.3 | element 10 |
| 17 | 6.118 | 1.5 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 2.019 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.85 | mm | 0.119 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.52 | mm | 0.0442 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00008 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00008 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 8.5 | mm | 0.068 | printed | TABLE-US-00008 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 12.8 | mm | 0.102 | printed | TABLE-US-00008 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 57.71 | mm | 0.462 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
