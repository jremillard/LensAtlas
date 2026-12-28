# Wide-angle lens, 10 elements, 3.2 mm, f/2.91

- lens: US12050364B2/example-2
- source: US12050364B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.91
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, image
pickup apparatus, and imaging system". It has 10 elements with spherical surfaces only. The focal
length is 3.2 mm at f/2.91, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.234 | 1.9 | 2.001 / 29.1 | element 1 |
| 2 | 12.083 | 14.92 | air |  |
| 3 | -52.303 | 1.05 | 2.001 / 29.1 | element 2 |
| 4 | 15.958 | 3.39 | air |  |
| 5 | -20.211 | 0.85 | 1.95375 / 32.3 | element 3 |
| 6 | 430.947 | 2.92 | air |  |
| 7 | 251.947 | 3.9 | 1.76182 / 26.5 | element 4 |
| 8 | -15.877 | 11.47 | air |  |
| 9 | infinity | 11.69 | 1.51633 / 64.1 |  |
| 10 | infinity | 4.58 | air |  |
| 11 | infinity | 2.95 | air | stop |
| 12 | 48.345 | 0.5 | 1.7725 / 49.6 | element 5 |
| 13 | 8.249 | 4.33 | 1.59551 / 39.2 | element 6 |
| 14 | -31.525 | 0.15 | air |  |
| 15 | infinity | 11.69 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | 30.953 | 1.81 | 1.497 / 81.6 | element 7 |
| 18 | -27.246 | 4.52 | air |  |
| 19 | 13.258 | 3.12 | 1.497 / 81.6 | element 8 |
| 20 | -18.661 | 0.76 | air |  |
| 21 | -35.746 | 0.75 | 2.001 / 29.1 | element 9 |
| 22 | 7.125 | 5.17 | 1.48749 / 70.2 | element 10 |
| 23 | -13.655 | 13.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.21 | mm | 0.0528 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 5.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
