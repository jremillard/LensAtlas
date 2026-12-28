# Wide-angle lens, 5 elements, 2.987 mm, f/1.8

- lens: US12736801B2/embodiment-5
- source: US12736801B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.987
- f_number: 1.8
- half_field_deg: 65.04
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent
"Temperature-adjustable optical imaging lens". It has 5 elements with spherical surfaces only. The
focal length is 2.987 mm at f/1.8, with a half field of 65.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0354 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.43212008 | 1.574 | 1.6935 / 53.38 | element 1 |
| 2 | 2.970254901 | 2.836 | air |  |
| 3 | 4.806189588 | 2.124 | 1.84666 / 23.78 | element 2 |
| 4 | 2.810691193 | 1.374 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 7.615577695 | 4 | 1.744 / 44.9 | element 3 |
| 7 | -4.790012107 | 0.173 | air |  |
| 8 | 11.36367403 | 2.482 | 1.618 / 63.39 | element 4 |
| 9 | -3.123770073 | 0 | air |  |
| 10 | -3.123770073 | 0.4 | 1.92286 / 20.88 | element 5 |
| 11 | -8.000443249 | 0.827 | air |  |
| 12 | infinity | 0.7 | 1.5174 / 64.2 |  |
| 13 | infinity | 3.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9872 | mm | 0.0119 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.414 | mm | 0.0433 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.648 | mm | 0.125 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.593 | mm | 0.0367 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.249 | mm | 0.034 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.809 | mm | 0.0465 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
