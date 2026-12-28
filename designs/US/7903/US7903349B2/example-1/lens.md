# Camera lens, 5 elements, 6.53 mm, f/2

- lens: US7903349B2/example-1
- source: US7903349B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.53
- f_number: 2
- half_field_deg: 21.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 5 elements with spherical surfaces only. The focal length is 6.53 mm at f/2,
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
| 1 | -10.06 | 1 | 1.51823 / 58.9 | element 1 |
| 2 | 5.32 | 2.96 | air |  |
| 3 | -90.88 | 1.71 | 1.83481 / 42.7 | element 2 |
| 4 | -10.16 | 0.2 | air |  |
| 5 | 8.204 | 3.09 | 1.83481 / 42.7 | element 3 |
| 6 | -30.64 | 0.1 | air |  |
| 7 | infinity | 1.1 | air | stop |
| 8 | -22.23 | 0.79 | 1.92286 / 18.9 | element 4 |
| 9 | 5.557 | 0.47 | air |  |
| 10 | 9.699 | 2.59 | 1.83481 / 42.7 | element 5 |
| 11 | -8.053 | 7.43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.53 | mm | 0.0261 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
