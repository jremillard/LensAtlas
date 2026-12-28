# Camera lens, 5 elements, 4.5 mm, f/4

- lens: US7903349B2/example-7
- source: US7903349B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 4
- half_field_deg: 29.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.5 mm at f/4,
with a half field of 29.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.48 | 2 | 1.5503 / 46.3 | element 1 |
| 2 | 4.797 | 2.22 | air |  |
| 3 | 48 | 2.2 | 1.83849 / 42.3 | element 2 |
| 4 | -7.324 | 2 | air |  |
| 5 | 3.869 | 1.5 | 1.82851 / 43.4 | element 3 |
| 6 | 11.21 | 0.43 | air |  |
| 7 | infinity | 0.29 | air | stop |
| 8 | 20.15 | 0.87 | 1.92286 / 18.9 | element 4 |
| 9 | 2.547 | 0.8 | air |  |
| 10 | 7.659 | 2.35 | 1.81951 / 44.4 | element 5 |
| 11 | -4.894 | 3.28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
