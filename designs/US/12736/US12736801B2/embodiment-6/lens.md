# Wide-angle lens, 5 elements, 2.984 mm, f/1.7

- lens: US12736801B2/embodiment-6
- source: US12736801B2
- example: Embodiment 6, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.984
- f_number: 1.7
- half_field_deg: 65.04
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent
"Temperature-adjustable optical imaging lens". It has 5 elements with spherical surfaces only. The
focal length is 2.984 mm at f/1.7, with a half field of 65.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.041 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.55221896 | 1.574 | 1.6935 / 53.38 | element 1 |
| 2 | 2.970254901 | 2.836 | air |  |
| 3 | 4.725808986 | 2.119 | 1.84666 / 23.78 | element 2 |
| 4 | 2.810691193 | 1.374 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 7.858131568 | 4 | 1.744 / 44.9 | element 3 |
| 7 | -4.792874398 | 0.102 | air |  |
| 8 | 11.10636585 | 2.609 | 1.618 / 63.39 | element 4 |
| 9 | -3.152949082 | 0 | air |  |
| 10 | -3.152949082 | 0.4 | 1.92286 / 20.88 | element 5 |
| 11 | -7.939515111 | 0.763 | air |  |
| 12 | infinity | 0.7 | 1.5174 / 64.2 |  |
| 13 | infinity | 3.726 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9842 | mm | 0.0119 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.491 | mm | 0.0439 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.663 | mm | 0.133 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.636 | mm | 0.0371 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.279 | mm | 0.0342 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.933 | mm | 0.0475 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
