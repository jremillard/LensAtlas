# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9851529B2/example-4
- source: US9851529B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.30522 | 0.1533 | 1.83481 / 42.73 | element 1 |
| 2 | -67.62341 | 0.0069 | air |  |
| 3 | 1.57915 | 0.0759 | 1.497 / 81.54 | element 2 |
| 4 | 0.69094 | 0.331 | air |  |
| 5 | -2.21624 | 0.0517 | 1.84661 / 23.78 | element 3 |
| 6 | 1.22421 | 0.3348 | air |  |
| 7 | -2.59974 | 0.2276 | 1.90366 / 31.32 | element 4 |
| 8 | -1.49813 | 0.147 | air |  |
| 9 | 1.45145 | 0.1896 | 1.90366 / 31.32 | element 5 |
| 10 | -82.65258 | 0.2004 | air |  |
| 11 | -11.90692 | 0.0517 | 1.57501 / 41.5 | element 6 |
| 12 | 1.88873 | 0.1348 | air |  |
| 13 | -1.28411 | 0.0517 | 1.84666 / 23.78 | element 7 |
| 14 | -3.59597 | 0.1039 | 1.497 / 81.54 | element 8 |
| 15 | -1.68311 | 0.0069 | air |  |
| 16 | -11.24043 | 0.1 | 1.84661 / 23.78 | element 9 |
| 17 | -1.70877 | 0.0793 | air |  |
| 18 | infinity | 0.2299 | air | stop |
| 19 | 3.05158 | 0.0888 | 1.804 / 46.57 | element 10 |
| 20 | -14.43568 | 0.2338 | air |  |
| 21 | 10.92975 | 0.0414 | 1.62588 / 35.7 | element 11 |
| 22 | 1.16199 | 0.0493 | air |  |
| 23 | 3.37669 | 0.3276 | 1.497 / 81.54 | element 12 |
| 24 | -0.65083 | 0.0864 | 1.84661 / 23.78 | element 13 |
| 25 | -1.41048 | 0.0069 | air |  |
| 26 | -11.91561 | 0.0833 | 1.66672 / 48.32 | element 14 |
| 27 | -3.29631 | 0.3673 | air |  |
| 28 | 145.83132 | 0.1584 | 1.58913 / 61.14 | element 15 |
| 29 | -1.51938 | 0.8768 | air |  |
| 30 | infinity | 0.0793 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.2759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
