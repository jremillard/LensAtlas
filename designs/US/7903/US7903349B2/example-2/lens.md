# Camera lens, 5 elements, 6.54 mm, f/2

- lens: US7903349B2/example-2
- source: US7903349B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.54
- f_number: 2
- half_field_deg: 21.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 5 elements with spherical surfaces only. The focal length is 6.54 mm at f/2,
with a half field of 21.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.04 | 1 | 1.65412 / 39.7 | element 1 |
| 2 | 6.594 | 2.89 | air |  |
| 3 | 32.9 | 1.9 | 1.83481 / 42.7 | element 2 |
| 4 | -11.75 | 0.2 | air |  |
| 5 | 7.007 | 3.78 | 1.83481 / 42.7 | element 3 |
| 6 | 44.49 | 0.15 | air |  |
| 7 | infinity | 0.92 | air | stop |
| 8 | 25.86 | 0.8 | 1.92286 / 18.9 | element 4 |
| 9 | 3.943 | 0.62 | air |  |
| 10 | 6.072 | 2.61 | 1.83481 / 42.7 | element 5 |
| 11 | -16.11 | 5.58 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.54 | mm | 0.0262 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
