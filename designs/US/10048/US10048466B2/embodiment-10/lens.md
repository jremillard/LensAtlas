# Wide-angle lens, 7 elements, 2.88 mm, f/2.85

- lens: US10048466B2/embodiment-10
- source: US10048466B2
- example: Embodiment 10, TABLE-US-00026 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.85
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 7 elements with spherical surfaces
only. The focal length is 2.88 mm at f/2.85, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.354 | 1.03 | 1.8 / 42.2 | element 1 |
| 2 | 3.446 | 2.88 | air |  |
| 3 | 9.988 | 0.82 | 1.62 / 60.3 | element 2 |
| 4 | 3.422 | 0.9 | air |  |
| 5 | 6.978 | 3.94 | 1.923 / 18.9 | element 3 |
| 6 | 5.332 | 0.25 | air |  |
| 7 | infinity | 0.27 | air | stop |
| 8 | 8.101 | 2.82 | 1.804 / 46.6 | element 4 |
| 9 | -5.422 | 1.63 | air |  |
| 10 | 10.975 | 3.52 | 1.62 / 60.3 | element 5 |
| 11 | -3.462 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -3.461 | 0.6 | 1.847 / 23.8 | element 7 |
| 13 | -8.798 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 3.53 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00026 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.66 | mm | 0.0453 | printed | TABLE-US-00026 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.81 | mm | 0.0705 | printed | TABLE-US-00026 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 165.05 | mm | 1.32 | printed | TABLE-US-00026 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00026 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.68 | mm | 0.0374 | printed | TABLE-US-00026 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.11 | mm | 0.0569 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
