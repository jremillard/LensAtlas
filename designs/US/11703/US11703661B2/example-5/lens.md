# Telephoto lens, 17 elements, 100 mm, f/2.88

- lens: US11703661B2/example-5
- source: US11703661B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus".
It has 17 elements with spherical surfaces only. The focal length is 100 mm at f/2.88, with a half
field of 11.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.888 | 6.84 | 1.72369 / 53 | element 1 |
| 2 | -115.562 | 0.15 | air |  |
| 3 | 61.428 | 3.38 | 1.75473 / 50.2 | element 2 |
| 4 | 187.686 | 2.63 | air |  |
| 5 | -135.294 | 1.8 | 1.76718 / 26.7 | element 3 |
| 6 | 49.929 | 1.6 | air |  |
| 7 | 50.07 | 4.92 | 1.497 / 81.5 | element 4 |
| 8 | -192.389 | 0.3 | air |  |
| 9 | 82.266 | 3.38 | 1.53775 / 74.7 | element 5 |
| 10 | -287.607 | 1.5 | air |  |
| 11 | -113.832 | 1.4 | 1.70918 / 54.4 | element 6 |
| 12 | 34.188 | 4.6 | air |  |
| 13 | -103.7 | 1.35 | 1.66449 / 55.4 | element 7 |
| 14 | 34.735 | 4 | 1.81005 / 22.8 | element 8 |
| 15 | 458.768 | 29.4 | air |  |
| 16 | infinity | 2.14 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 96.696 | 4.58 | 1.73793 / 51.7 | element 9 |
| 19 | -81.642 | 0.5 | air |  |
| 20 | 99.748 | 6.46 | 1.618 / 63.3 | element 10 |
| 21 | -43.552 | 1.9 | 1.77125 / 29 | element 11 |
| 22 | -93.348 | 8.15 | air |  |
| 23 | -51.925 | 1.45 | 1.952 / 33.1 | element 12 |
| 24 | 76.545 | 9.2 | air |  |
| 25 | 138.178 | 4.84 | 1.66343 / 33.5 | element 13 |
| 26 | -42.688 | 26.23 | air |  |
| 27 | 304.844 | 5.4 | 1.51702 / 56.5 | element 14 |
| 28 | -30.611 | 1.6 | 2.001 / 29.1 | element 15 |
| 29 | -159.422 | 3 | air |  |
| 30 | -69.902 | 1.5 | 1.73865 / 28.7 | element 16 |
| 31 | 33.51 | 5.89 | 2.001 / 29.1 | element 17 |
| 32 | 264.92 | 10 | air |  |
| 33 | infinity | 1.26 | 1.51633 / 64 |  |
| 34 | infinity | 4.95 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.78 | mm | 0.0631 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
