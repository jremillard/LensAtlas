# Wide-angle lens, 8 elements, 4.99 mm, f/1.6

- lens: US9494770B2/example-3
- source: US9494770B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 1.6
- half_field_deg: 48.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the same". It has 8 elements with spherical surfaces only. The focal length is 4.99 mm
at f/1.6, with a half field of 48.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.4933 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 7.716 | 1.43 | air |  |
| 3 | 6.9186 | 2.84 | 1.84666 / 23.88 | element 2 |
| 4 | 5.3815 | 4.67 | air |  |
| 5 | 421.8504 | 4.05 | 1.51742 / 52.43 | element 3 |
| 6 | 6.2057 | 1.42 | air |  |
| 7 | 13.0509 | 3 | 1.84666 / 23.88 | element 4 |
| 8 | -24.3056 | 1.11 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 28.2334 | 2.32 | 1.804 / 46.58 | element 5 |
| 11 | -4.3799 | 0.3 | 1.84666 / 23.88 | element 6 |
| 12 | 14.6644 | 1.38 | air |  |
| 13 | -130.6139 | 1.92 | 1.83481 / 42.73 | element 7 |
| 14 | -9.3501 | 0.8 | air |  |
| 15 | 12.5845 | 4 | 1.83481 / 42.73 | element 8 |
| 16 | -54.7538 | 0.67 | air |  |
| 17 | infinity | 1.06 | 1.51633 / 64.14 |  |
| 18 | infinity | 4.52 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.89 | mm | 0.0236 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
