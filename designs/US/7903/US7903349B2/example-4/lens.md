# Camera lens, 5 elements, 6.08 mm, f/2.8

- lens: US7903349B2/example-4
- source: US7903349B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: 2.8
- half_field_deg: 22.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 5 elements with spherical surfaces only. The focal length is 6.08 mm at f/2.8,
with a half field of 22.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.31 | 0.93 | 1.58144 / 40.7 | element 1 |
| 2 | 6.168 | 2.11 | air |  |
| 3 | 33.55 | 2.18 | 1.883 / 40.8 | element 2 |
| 4 | -8.84 | 0.2 | air |  |
| 5 | 4.94 | 2.35 | 1.883 / 40.8 | element 3 |
| 6 | 10.71 | 0.17 | air |  |
| 7 | infinity | 0.96 | air | stop |
| 8 | 20.01 | 1 | 2.14352 / 17.8 | element 4 |
| 9 | 3.281 | 0.6 | air |  |
| 10 | 6.086 | 2.97 | 1.883 / 40.8 | element 5 |
| 11 | -8.518 | 3.73 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.0243 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
