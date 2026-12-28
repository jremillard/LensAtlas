# Camera lens, 6 elements, 12 mm, f/2

- lens: US7787196B2/example-2
- source: US7787196B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 12 mm at f/2, with a half field of 17.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.01 | 3 | 1.8348 / 42.7 | element 1 |
| 2 | 52.27 | 0.21 | air |  |
| 3 | infinity | 0.54 | air | stop |
| 4 | -8.1 | 0.85 | 1.7174 / 29.5 | element 2 |
| 5 | 4.67 | 4.06 | 1.8348 / 42.7 | element 3 |
| 6 | -9.65 | 0.15 | air |  |
| 7 | 14.5 | 1.71 | 1.8348 / 42.7 | element 4 |
| 8 | 106.69 | 1.6 | air |  |
| 9 | -4.91 | 0.65 | 1.6129 / 37 | element 5 |
| 10 | -78.58 | 2.15 | 1.62041 / 60.3 | element 6 |
| 11 | -13.65 | 3.88 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
