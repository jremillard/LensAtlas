# Camera lens, 8 elements, 16.011 mm, f/2.01

- lens: US9638891B2/example-4
- source: US9638891B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.011
- f_number: 2.01
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 16.011 mm at f/2.01, with a half field of
13.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.02553 | 3.12 | 1.5168 / 64.2 | element 1 |
| 2 | -69.76214 | 0.1 | air |  |
| 3 | 10.26887 | 3.47 | 1.48749 / 70.24 | element 2 |
| 4 | 5.83708 | 4.95 | air |  |
| 5 | -7.40582 | 0.89 | 1.52249 / 59.83 | element 3 |
| 6 | 16.27926 | 0.78 | air |  |
| 7 | infinity | 3.39 | 1.71299 / 53.87 | element 4 |
| 8 | -11.64172 | 1.5 | air |  |
| 9 | infinity | 1.79 | air | stop |
| 10 | infinity | 3.77 | 1.62041 / 60.29 | element 5 |
| 11 | -8.141 | 2.66 | 1.84666 / 23.78 | element 6 |
| 12 | -11.59162 | 0.1 | air |  |
| 13 | 20.52406 | 0.96 | 1.59551 / 39.24 | element 7 |
| 14 | 8.238 | 3.26 | 1.497 / 81.54 | element 8 |
| 15 | -281.17808 | 14.64 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.011 | mm | 0.064 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
