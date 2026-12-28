# Telephoto lens, 17 elements, 100.56 mm, f/2.88

- lens: US11703661B2/example-4
- source: US11703661B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.56
- f_number: 2.88
- half_field_deg: 10.96
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus".
It has 17 elements with spherical surfaces only. The focal length is 100.56 mm at f/2.88, with a
half field of 10.96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.301 | 6.92 | 1.6779 / 55.3 | element 1 |
| 2 | -140.449 | 0.15 | air |  |
| 3 | 60.069 | 3.9 | 1.734 / 51.5 | element 2 |
| 4 | 179.181 | 5.61 | air |  |
| 5 | -123.023 | 1.8 | 1.72825 / 28.5 | element 3 |
| 6 | 47.91 | 1.6 | air |  |
| 7 | 48.252 | 4.73 | 1.497 / 81.5 | element 4 |
| 8 | -245.435 | 0.3 | air |  |
| 9 | 106.865 | 3.24 | 1.53775 / 74.7 | element 5 |
| 10 | -160.965 | 1.5 | air |  |
| 11 | -138.673 | 1.4 | 1.713 / 53.9 | element 6 |
| 12 | 38.647 | 4.6 | air |  |
| 13 | -108.055 | 1.35 | 1.62299 / 58.2 | element 7 |
| 14 | 38.261 | 3.87 | 1.78472 / 25.7 | element 8 |
| 15 | 1725.722 | 28.5 | air |  |
| 16 | infinity | 2.14 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 101.45 | 4.54 | 1.6935 / 50.8 | element 9 |
| 19 | -74.783 | 0.5 | air |  |
| 20 | 113.453 | 5.08 | 1.618 / 63.3 | element 10 |
| 21 | -45.503 | 1.9 | 1.8515 / 40.8 | element 11 |
| 22 | -87.568 | 8.27 | air |  |
| 23 | -54.351 | 1.45 | 1.95375 / 32.3 | element 12 |
| 24 | 112.373 | 10.01 | air |  |
| 25 | 118.615 | 4.17 | 1.6134 / 44.3 | element 13 |
| 26 | -48.941 | 23.1 | air |  |
| 27 | 265.014 | 5.14 | 1.717 / 47.9 | element 14 |
| 28 | -33.444 | 1.6 | 2.001 / 29.1 | element 15 |
| 29 | -309.84 | 3 | air |  |
| 30 | -59.951 | 1.5 | 1.762 / 40.1 | element 16 |
| 31 | 34.818 | 4.21 | 2.001 / 29.1 | element 17 |
| 32 | 121.9 | 10 | air |  |
| 33 | infinity | 1.26 | 1.51633 / 64 |  |
| 34 | infinity | 4.43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.56 | mm | 0.402 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.26 | mm | 0.061 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
