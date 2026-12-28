# Telephoto lens, 6 elements, 18.3 mm, f/2

- lens: US7787196B2/example-12
- source: US7787196B2
- example: Example 12, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has
6 elements with spherical surfaces only. The focal length is 18.3 mm at f/2, with a half field of
11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.68 | 4.35 | 1.755 / 52.3 | element 1 |
| 2 | 66.97 | 0.25 | air |  |
| 3 | infinity | 1.25 | air | stop |
| 4 | -17 | 0.61 | 1.8467 / 23.8 | element 2 |
| 5 | 8.88 | 3.4 | 1.5831 / 59.4 | element 3 |
| 6 | -18.77 | 0.86 | air |  |
| 7 | 18.21 | 1.72 | 1.755 / 52.3 | element 4 |
| 8 | -120.68 | 1.61 | air |  |
| 9 | -4.71 | 1.58 | 1.9229 / 18.9 | element 5 |
| 10 | -4.77 | 1.11 | 1.713 / 53.9 | element 6 |
| 11 | -9.08 | 2.38 | air |  |
| 12 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
