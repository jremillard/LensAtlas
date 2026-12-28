# Wide-angle lens, 10 elements, 3.21 mm, f/2.91

- lens: US12050364B2/example-3
- source: US12050364B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 10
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
pickup apparatus, and imaging system". It has 10 elements with spherical surfaces only. The focal
length is 3.21 mm at f/2.91, with a half field of 90.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.436 | 1.9 | 2.00069 / 25.5 | element 1 |
| 2 | 12.088 | 12.33 | air |  |
| 3 | -49.357 | 1.05 | 2.001 / 29.1 | element 2 |
| 4 | 32.411 | 3 | air |  |
| 5 | -112.521 | 0.85 | 2.001 / 29.1 | element 3 |
| 6 | 35.545 | 14.4 | air |  |
| 7 | -202.852 | 3.9 | 2.001 / 29.1 | element 4 |
| 8 | -32.408 | 13.54 | air |  |
| 9 | infinity | 11.62 | 1.8515 / 40.8 |  |
| 10 | infinity | 4.23 | air |  |
| 11 | infinity | 4.8 | air | stop |
| 12 | 65.452 | 0.5 | 1.71999 / 50.2 | element 5 |
| 13 | 8.044 | 2.9 | 1.5927 / 35.3 | element 6 |
| 14 | -87.265 | 0.15 | air |  |
| 15 | infinity | 11.62 | 1.8515 / 40.8 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | 17.805 | 1.91 | 1.48749 / 70.2 | element 7 |
| 18 | -43.242 | 4.87 | air |  |
| 19 | 14.578 | 2.82 | 1.497 / 81.6 | element 8 |
| 20 | -35.244 | 0.78 | air |  |
| 21 | -736.379 | 0.75 | 2.00069 / 25.5 | element 9 |
| 22 | 7.315 | 5.03 | 1.497 / 81.6 | element 10 |
| 23 | -19.079 | 13.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.21 | mm | 0.0528 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 5.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
