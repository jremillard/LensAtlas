# Camera lens, 16 elements, 1 mm, f/1.9

- lens: US9612424B2/example-1
- source: US9612424B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of 34
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.170228 | 0.3735 | 1.883 / 40.76 | element 1 |
| 2 | -17.160465 | 0.098 | 1.497 / 81.54 | element 2 |
| 3 | 0.931126 | 0.4842 | air |  |
| 4 | 2.0101 | 0.062 | 1.883 / 40.76 | element 3 |
| 5 | 0.974087 | 0.3763 | air |  |
| 6 | -1.064022 | 0.0528 | 1.80809 / 22.76 | element 4 |
| 7 | 1.745139 | 0.305 | 1.51633 / 64.14 | element 5 |
| 8 | -1.745139 | 0.008 | air |  |
| 9 | infinity | 0.2221 | 1.85026 / 32.27 | element 6 |
| 10 | -1.592579 | 0.0076 | air |  |
| 11 | 1.901365 | 0.1969 | 1.84666 / 23.88 | element 7 |
| 12 | 45.633058 | 0.2443 | air |  |
| 13 | 39.318248 | 0.1763 | 1.755 / 52.32 | element 8 |
| 14 | -1.361496 | 0.048 | 1.51742 / 52.43 | element 9 |
| 15 | 1.857037 | 0.3951 | air |  |
| 16 | infinity | 0.2546 | air | stop |
| 17 | 14.626601 | 0.056 | 1.83481 / 42.73 | element 10 |
| 18 | 1.137681 | 0.2174 | 1.497 / 81.54 | element 11 |
| 19 | -1.847704 | 0.0688 | air |  |
| 20 | -0.869676 | 0.048 | 1.51742 / 52.43 | element 12 |
| 21 | -1.435003 | 0.0287 | air |  |
| 22 | -5.516513 | 0.2774 | 1.497 / 81.54 | element 13 |
| 23 | -0.736632 | 0.0512 | 1.84666 / 23.88 | element 14 |
| 24 | -1.332339 | 0.008 | air |  |
| 25 | -5.128717 | 0.3584 | 1.64 / 60.08 | element 15 |
| 26 | -1.487628 | 0.008 | air |  |
| 27 | 5.773 | 0.1781 | 1.83481 / 42.73 | element 16 |
| 28 | -5.773 | 0.2001 | air |  |
| 29 | infinity | 0.092 | 1.51633 / 64.14 |  |
| 30 | infinity | 1.1183 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
