# Wide-angle lens, 11 elements, 3.02 mm, f/2.8

- lens: US11892708B2/example-5
- source: US11892708B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.8
- half_field_deg: 99.67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 11 elements with spherical surfaces only. The focal length is 3.02 mm at
f/2.8, with a half field of 99.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 99.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.335 | 1.1 | 2.001 / 29.1 | element 1 |
| 2 | 7.424 | 6.76 | air |  |
| 3 | 286.662 | 0.6 | 2.001 / 29.1 | element 2 |
| 4 | 12.363 | 4.48 | air |  |
| 5 | -12.962 | 0.6 | 1.883 / 40.8 | element 3 |
| 6 | 18.337 | 1.15 | air |  |
| 7 | 31.801 | 3.11 | 1.84666 / 23.9 | element 4 |
| 8 | -12.417 | 3.47 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 |  |
| 10 | infinity | 6.85 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 26.581 | 0.8 | 1.883 / 40.8 | element 5 |
| 13 | 8.264 | 0.15 | air |  |
| 14 | 8.47 | 4.38 | 1.54072 / 47.2 | element 6 |
| 15 | -13.128 | 2.17 | air |  |
| 16 | infinity | 10 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.03 | air |  |
| 18 | 9.163 | 2.19 | 1.43875 / 94.7 | element 7 |
| 19 | -230.699 | 0.13 | air |  |
| 20 | 23.408 | 0.5 | 2.001 / 29.1 | element 8 |
| 21 | 6.789 | 3.52 | 1.497 / 81.5 | element 9 |
| 22 | -14.303 | 0.15 | air |  |
| 23 | -50.245 | 0.5 | 2.001 / 29.1 | element 10 |
| 24 | 11.044 | 2.7 | 1.8081 / 22.8 | element 11 |
| 25 | -33.265 | 13.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.5 | mm | 0.054 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 5.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
