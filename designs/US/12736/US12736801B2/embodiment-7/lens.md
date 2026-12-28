# Wide-angle lens, 5 elements, 2.953 mm, f/1.6

- lens: US12736801B2/embodiment-7
- source: US12736801B2
- example: Embodiment 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.953
- f_number: 1.6
- half_field_deg: 65.04
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent
"Temperature-adjustable optical imaging lens". It has 5 elements with spherical surfaces only. The
focal length is 2.953 mm at f/1.6, with a half field of 65.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0361 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.54256617 | 1.574 | 1.6935 / 53.38 | element 1 |
| 2 | 2.970254901 | 2.836 | air |  |
| 3 | 5.013929747 | 2.354 | 1.84666 / 23.78 | element 2 |
| 4 | 2.810691193 | 1.374 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 8.165908775 | 4 | 1.744 / 44.9 | element 3 |
| 7 | -4.694112262 | 0.025 | air |  |
| 8 | 10.0339955 | 2.423 | 1.618 / 63.39 | element 4 |
| 9 | -3.217581268 | 0 | air |  |
| 10 | -3.217581268 | 0.4 | 1.92286 / 20.88 | element 5 |
| 11 | -8.059176865 | 0.711 | air |  |
| 12 | infinity | 0.7 | 1.5174 / 64.2 |  |
| 13 | infinity | 3.674 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9528 | mm | 0.0118 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.029 | mm | 0.0482 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.843 | mm | 0.119 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.629 | mm | 0.037 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.245 | mm | 0.034 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.073 | mm | 0.0486 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
