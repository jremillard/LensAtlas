# Wide-angle lens, 10 elements, 3.25 mm, f/2.8

- lens: US11252394B2/embodiment-2
- source: US11252394B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.8
- half_field_deg: 79.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and imaging apparatus
including the same". It has 10 elements with spherical surfaces only. The focal length is 3.25 mm at
f/2.8, with a half field of 79.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.253 | 1.75 | 1.95375 / 32.3 | element 1 |
| 2 | 8.333 | 7.72 | air |  |
| 3 | 16.867 | 0.95 | 1.841 / 43.2 | element 2 |
| 4 | 6.574 | 2.66 | air |  |
| 5 | -63.543 | 1 | 1.8475 / 43 | element 3 |
| 6 | 16.412 | 0.07 | air |  |
| 7 | 9.874 | 1.56 | 1.92286 / 18.9 | element 4 |
| 8 | 14.686 | 5.29 | air |  |
| 9 | infinity | 8 | 1.883 / 40.8 | element 5 |
| 10 | -33.333 | 8.26 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 20 | 8 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 7.9 | air |  |
| 14 | 21.772 | 2.26 | 1.43875 / 94.9 | element 7 |
| 15 | -32.397 | 1 | air |  |
| 16 | -27.028 | 2.62 | 1.456 / 90.9 | element 8 |
| 17 | -9.753 | 0.66 | air |  |
| 18 | -8.981 | 1.2 | 1.963 / 24.1 | element 9 |
| 19 | -18.86 | 0.5 | air |  |
| 20 | 17.051 | 3.5 | 1.43875 / 94.7 | element 10 |
| 21 | -24.348 | 14.73 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.73 | mm | 0.0589 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 79.1 deg | 4.4 | mm | 0.088 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
