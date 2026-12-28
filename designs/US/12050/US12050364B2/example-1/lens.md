# Wide-angle lens, 10 elements, 3.21 mm, f/2.91

- lens: US12050364B2/example-1
- source: US12050364B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.91
- half_field_deg: 95.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, image
pickup apparatus, and imaging system". It has 10 elements with spherical surfaces only. The focal
length is 3.21 mm at f/2.91, with a half field of 95.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.291 | 1.9 | 2.001 / 29.1 | element 1 |
| 2 | 11.855 | 12.09 | air |  |
| 3 | -45.428 | 1.05 | 1.713 / 53.9 | element 2 |
| 4 | 15.009 | 10.52 | air |  |
| 5 | -35.359 | 0.85 | 1.90043 / 37.4 | element 3 |
| 6 | 28.556 | 1.35 | air |  |
| 7 | 41.9 | 3.9 | 1.60342 / 38 | element 4 |
| 8 | -15.226 | 7.1 | air |  |
| 9 | infinity | 11.37 | 1.8515 / 40.8 |  |
| 10 | infinity | 6.96 | air |  |
| 11 | infinity | 1.74 | air | stop |
| 12 | -358.576 | 0.5 | 1.755 / 52.3 | element 5 |
| 13 | 10.047 | 3.13 | 1.5927 / 35.3 | element 6 |
| 14 | -21.792 | 0.5 | air |  |
| 15 | infinity | 11.37 | 1.8515 / 40.8 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | 16.882 | 2.5 | 1.48749 / 70.2 | element 7 |
| 18 | -143.856 | 3.78 | air |  |
| 19 | 15.011 | 2.75 | 1.497 / 81.6 | element 8 |
| 20 | -44.314 | 0.59 | air |  |
| 21 | 39.517 | 0.75 | 2.00069 / 25.5 | element 9 |
| 22 | 7.122 | 5.92 | 1.497 / 81.6 | element 10 |
| 23 | -38.109 | 13.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.21 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 5.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
