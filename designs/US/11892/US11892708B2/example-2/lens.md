# Wide-angle lens, 10 elements, 5.13 mm, f/2.91

- lens: US11892708B2/example-2
- source: US11892708B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.13
- f_number: 2.91
- half_field_deg: 95.49
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 10 elements with spherical surfaces only. The focal length is 5.13 mm at
f/2.91, with a half field of 95.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.835 | 1.9 | 1.8515 / 40.8 | element 1 |
| 2 | 11.044 | 5.89 | air |  |
| 3 | 16.936 | 1.05 | 2.001 / 29.1 | element 2 |
| 4 | 10.396 | 7.26 | air |  |
| 5 | -14.348 | 0.85 | 1.8515 / 40.8 | element 3 |
| 6 | 78.512 | 1.83 | air |  |
| 7 | -171.522 | 3.9 | 1.9165 / 31.6 | element 4 |
| 8 | -16.12 | 6.99 | air |  |
| 9 | infinity | 13.4 | 1.51633 / 64.1 |  |
| 10 | infinity | 2.05 | air |  |
| 11 | infinity | 1.65 | air | stop |
| 12 | 32.437 | 0.5 | 1.90043 / 37.4 | element 5 |
| 13 | 11.736 | 3 | 1.54072 / 47.2 | element 6 |
| 14 | -19.189 | 0.15 | air |  |
| 15 | infinity | 13.4 | 1.51633 / 64.1 |  |
| 16 | infinity | 2.17 | air |  |
| 17 | 40.449 | 2 | 1.80809 / 22.8 | element 7 |
| 18 | -112.028 | 0.15 | air |  |
| 19 | 19.706 | 4.25 | 1.497 / 81.6 | element 8 |
| 20 | -26.991 | 0.32 | air |  |
| 21 | -125.299 | 0.75 | 2.00069 / 25.5 | element 9 |
| 22 | 9.886 | 6.9 | 1.497 / 81.6 | element 10 |
| 23 | -22.112 | 13.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.21 | mm | 0.0528 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 8.55 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
