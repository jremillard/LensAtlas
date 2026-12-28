# Telephoto lens, 17 elements, 392 mm, f/2.88

- lens: US11150466B2/example-1
- source: US11150466B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.88
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 392 mm at
f/2.88, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.519 | 16.15 | 1.618 / 63.4 | element 1 |
| 2 | 1237.782 | 99.07 | air |  |
| 3 | 91.53 | 18.28 | 1.437 / 95.1 | element 2 |
| 4 | -205.819 | 2 | 1.6134 / 44.27 | element 3 |
| 5 | 62.066 | 1.93 | air |  |
| 6 | 57.229 | 11.51 | 1.437 / 95.1 | element 4 |
| 7 | 150.871 | 26.68 | air |  |
| 8 | 69.632 | 4.2 | 1.79952 / 42.22 | element 5 |
| 9 | 36.781 | 11.9 | 1.437 / 95.1 | element 6 |
| 10 | 122.301 | 38.11 | air |  |
| 11 | -280.484 | 2.4 | 1.72916 / 54.68 | element 7 |
| 12 | 56.242 | 4.3 | 1.89286 / 20.36 | element 8 |
| 13 | 120.046 | 5 | air |  |
| 14 | infinity | 28.83 | air | stop |
| 15 | 58.292 | 2.4 | 1.72 / 43.69 | element 9 |
| 16 | 38.857 | 8.11 | 1.53775 / 74.7 | element 10 |
| 17 | -154.955 | 4.91 | air |  |
| 18 | 62.73 | 5.16 | 1.883 / 40.76 | element 11 |
| 19 | -232.969 | 1.8 | 1.59522 / 67.74 | element 12 |
| 20 | 32.442 | 5.37 | air |  |
| 21 | -96.657 | 1.8 | 1.53775 / 74.7 | element 13 |
| 22 | 70.777 | 6.93 | air |  |
| 23 | 87.618 | 10.28 | 1.78472 / 25.68 | element 14 |
| 24 | -29.266 | 2.2 | 1.89286 / 20.36 | element 15 |
| 25 | -62.544 | 10.4 | air |  |
| 26 | -48.695 | 2.2 | 1.89286 / 20.36 | element 16 |
| 27 | 111.184 | 6.65 | air |  |
| 28 | 58.701 | 8.79 | 1.58144 / 40.75 | element 17 |
| 29 | -117.297 | 32.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.16 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
