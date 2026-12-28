# Wide-angle lens, 10 elements, 3.79 mm, f/1.65

- lens: US10007086B2/embodiment-5
- source: US10007086B2
- example: Embodiment 5, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 1.65
- half_field_deg: 47.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 10 elements with spherical surfaces
only. The focal length is 3.79 mm at f/1.65, with a half field of 47.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.995 | 0.8 | 1.652 / 58.5 | element 1 |
| 2 | 2.97 | 1.1 | air |  |
| 3 | 20.068 | 0.6 | 1.648 / 33.8 | element 2 |
| 4 | 6.556 | 0.01 | 1.514 / 38.8 | element 3 |
| 5 | 6.564 | 2.75 | 1.923 / 18.9 | element 4 |
| 6 | -19.242 | 0.23 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 16.577 | 1.83 | 1.804 / 46.6 | element 5 |
| 9 | -5.398 | 0.01 | 1.514 / 38.8 | element 6 |
| 10 | -5.402 | 0.6 | 1.959 / 17.5 | element 7 |
| 11 | 13.216 | 0.36 | air |  |
| 12 | -26.451 | 2.32 | 1.804 / 46.6 | element 8 |
| 13 | -5.584 | 0.1 | air |  |
| 14 | 37.512 | 1.51 | 1.804 / 46.6 | element 9 |
| 15 | -14.223 | 0.1 | air |  |
| 16 | 6.463 | 2.48 | 1.697 / 55.5 | element 10 |
| 17 | 6.525 | 1.5 | air |  |
| 18 | infinity | 0.8 | 1.517 / 64.2 |  |
| 19 | infinity | 1.716 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.96 | mm | 0.0397 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.3 | mm | 0.122 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.26 | mm | 0.0421 | printed | TABLE-US-00010 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00010 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 8.39 | mm | 0.0671 | printed | TABLE-US-00010 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 13 | mm | 0.104 | printed | TABLE-US-00010 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 56.05 | mm | 0.448 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
