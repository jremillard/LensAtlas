# Telephoto lens, 6 elements, 48.471 mm, f/2.86

- lens: US10788653B2/example-4
- source: US10788653B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.471
- f_number: 2.86
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements with spherical surfaces only. The focal length is 48.471 mm at f/2.86, with a half
field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.4835 | 4.241 | 1.73505 / 54.5 | element 1 |
| 2 | 93.10077 | 5.424 | air |  |
| 3 | infinity | 3.264 | air | stop |
| 4 | -23.89481 | 3.836 | 1.71553 / 29.22 | element 2 |
| 5 | 10.9026 | 1.081 | air |  |
| 6 | 25.69589 | 3.729 | 1.59522 / 67.73 | element 3 |
| 7 | -23.77895 | 5.928 | air |  |
| 8 | 40.93421 | 3.629 | 1.85001 / 41.92 | element 4 |
| 9 | -22.85744 | 2.362 | air |  |
| 10 | -22.19668 | 1 | 1.85 / 43 | element 5 |
| 11 | 13.67892 | 5.387 | air |  |
| 12 | 74.35211 | 4.873 | 1.65733 / 49.13 | element 6 |
| 13 | -13.58435 | 10 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.236 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.471 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.895 | mm | 0.0516 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
