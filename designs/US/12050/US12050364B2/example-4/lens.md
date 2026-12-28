# Wide-angle lens, 9 elements, 3.21 mm, f/2.91

- lens: US12050364B2/example-4
- source: US12050364B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.91
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, image
pickup apparatus, and imaging system". It has 9 elements with spherical surfaces only. The focal
length is 3.21 mm at f/2.91, with a half field of 90.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.986 | 1.9 | 2.001 / 29.1 | element 1 |
| 2 | 11.822 | 12.43 | air |  |
| 3 | -30.002 | 1.05 | 1.90043 / 37.4 | element 2 |
| 4 | 22.685 | 14.27 | air |  |
| 5 | -37.095 | 5.04 | 1.90366 / 31.3 | element 3 |
| 6 | -20.209 | 18.56 | air |  |
| 7 | infinity | 16.9 | 1.8515 / 40.8 |  |
| 8 | infinity | 10 | air |  |
| 9 | infinity | 1.26 | air | stop |
| 10 | 16.261 | 0.5 | 1.90043 / 37.4 | element 4 |
| 11 | 8.175 | 2.45 | 1.6398 / 34.5 | element 5 |
| 12 | 33.379 | 0.41 | air |  |
| 13 | infinity | 8.54 | 1.8515 / 40.8 |  |
| 14 | infinity | 2.42 | air |  |
| 15 | 64.655 | 1.72 | 1.48749 / 70.2 | element 6 |
| 16 | -38.843 | 5 | air |  |
| 17 | 11.372 | 2.91 | 1.497 / 81.6 | element 7 |
| 18 | -63.549 | 0.6 | air |  |
| 19 | 33.099 | 0.75 | 1.95375 / 32.3 | element 8 |
| 20 | 6.951 | 4.8 | 1.497 / 81.6 | element 9 |
| 21 | -37.414 | 13.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.21 | mm | 0.0528 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 5.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
