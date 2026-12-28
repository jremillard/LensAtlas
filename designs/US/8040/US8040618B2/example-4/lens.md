# Camera lens, 6 elements, 4.54 mm, f/4

- lens: US8040618B2/example-4
- source: US8040618B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 4
- half_field_deg: 29.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 4.54 mm at f/4,
with a half field of 29.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.661 | 2.2 | 1.883 / 40.8 | element 1 |
| 2 | 2.841 | 1.78 | air |  |
| 3 | 34.09 | 1.6 | 1.92286 / 18.9 | element 2 |
| 4 | -6.352 | 0.1 | air |  |
| 5 | infinity | 0.98 | air | stop |
| 6 | -6.298 | 0.7 | 1.92286 / 18.9 | element 3 |
| 7 | 12.83 | 0.75 | air |  |
| 8 | -59.8 | 2.59 | 1.713 / 53.9 | element 4 |
| 9 | -4.704 | 1.19 | air |  |
| 10 | 8.701 | 2.42 | 1.755 / 52.3 | element 5 |
| 11 | -7.66 | 1.1 | air |  |
| 12 | -4.999 | 0.65 | 1.92286 / 18.9 | element 6 |
| 13 | -10 | 4.59 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
