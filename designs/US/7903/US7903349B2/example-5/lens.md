# Camera lens, 5 elements, 6.44 mm, f/4

- lens: US7903349B2/example-5
- source: US7903349B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.44
- f_number: 4
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 5 elements with spherical surfaces only. The focal length is 6.44 mm at f/4,
with a half field of 21.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.87 | 0.9 | 1.58144 / 40.7 | element 1 |
| 2 | 4.411 | 2.22 | air |  |
| 3 | 19.01 | 1.67 | 1.83481 / 42.7 | element 2 |
| 4 | -14.9 | 0.2 | air |  |
| 5 | 5.633 | 2.14 | 1.83481 / 42.7 | element 3 |
| 6 | -46.52 | 0.39 | air |  |
| 7 | infinity | 0.89 | air | stop |
| 8 | 86.95 | 0.8 | 1.92286 / 18.9 | element 4 |
| 9 | 3.171 | 0.8 | air |  |
| 10 | 6.346 | 2.46 | 1.83481 / 42.7 | element 5 |
| 11 | -10.47 | 4.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.44 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
