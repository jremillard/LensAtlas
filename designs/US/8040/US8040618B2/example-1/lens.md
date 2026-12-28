# Camera lens, 6 elements, 4.74 mm, f/2

- lens: US8040618B2/example-1
- source: US8040618B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2
- half_field_deg: 28.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 4.74 mm at f/2,
with a half field of 28.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.78 | 2.1 | 1.7725 / 49.6 | element 1 |
| 2 | 2.891 | 1.8 | air |  |
| 3 | 26.77 | 2.5 | 2.0033 / 28.3 | element 2 |
| 4 | -7.428 | 0.1 | air |  |
| 5 | infinity | 1.45 | air | stop |
| 6 | -10.71 | 0.81 | 1.92286 / 18.9 | element 3 |
| 7 | 11.19 | 0.75 | air |  |
| 8 | infinity | 2.31 | 1.741 / 52.6 | element 4 |
| 9 | -5.705 | 0.2 | air |  |
| 10 | 11.75 | 2.89 | 1.72916 / 54.7 | element 5 |
| 11 | -8.062 | 1.04 | air |  |
| 12 | -6.052 | 0.65 | 1.92286 / 18.9 | element 6 |
| 13 | -10.02 | 4.95 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
