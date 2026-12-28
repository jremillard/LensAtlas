# Camera lens, 5 elements, 6.54 mm, f/2

- lens: US7903349B2/example-3
- source: US7903349B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | -8.979 | 1 | 1.62004 / 36.3 | element 1 |
| 2 | 7.038 | 2.41 | air |  |
| 3 | 28.58 | 2.04 | 1.883 / 40.8 | element 2 |
| 4 | -12.35 | 0.2 | air |  |
| 5 | 6.886 | 3.87 | 1.83481 / 42.7 | element 3 |
| 6 | 49.94 | 0.14 | air |  |
| 7 | infinity | 0.9 | air | stop |
| 8 | 19.82 | 0.97 | 1.92286 / 18.9 | element 4 |
| 9 | 3.592 | 0.48 | air |  |
| 10 | 5.115 | 2.68 | 1.883 / 40.8 | element 5 |
| 11 | -39.01 | 4.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.54 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
