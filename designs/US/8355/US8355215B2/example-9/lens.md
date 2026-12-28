# Camera lens, 6 elements, 8.88 mm, f/1.8

- lens: US8355215B2/example-9
- source: US8355215B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.88
- f_number: 1.8
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 6 elements with spherical surfaces only. The focal length is 8.88 mm at f/1.8,
with a half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0612 | 2.2321 | 1.58913 / 61.1 | element 1 |
| 2 | 5.147 | 1.2341 | air |  |
| 3 | 7.5618 | 2.7 | 1.883 / 40.8 | element 2 |
| 4 | -29.034 | 1.7515 | air |  |
| 5 | -6.5625 | 0.8 | 1.92286 / 18.9 | element 3 |
| 6 | 19.8827 | 0.2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | infinity | 2.9 | 1.85026 / 32.3 | element 4 |
| 9 | -6.5508 | 0.15 | air |  |
| 10 | 11.0028 | 3.0323 | 1.755 / 52.3 | element 5 |
| 11 | -11.0028 | 1 | air |  |
| 12 | -7.4992 | 0.9087 | 1.84666 / 23.8 | element 6 |
| 13 | -69.4406 | 4.3025 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.88 | mm | 0.0355 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.1 | mm | 0.129 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.04 | mm | 0.0563 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.7 | mm | 0.0616 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.75 | mm | 0.062 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
