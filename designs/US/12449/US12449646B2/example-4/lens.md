# Telephoto lens, 17 elements, 130.95 mm, f/1.86

- lens: US12449646B2/example-4
- source: US12449646B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.95
- f_number: 1.86
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 17 elements with spherical surfaces only. The focal length is
130.95 mm at f/1.86, with a half field of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.715 | 6.98 | 1.84666 / 23.8 | element 1 |
| 2 | 245.193 | 0.35 | air |  |
| 3 | 62.217 | 9.16 | 1.497 / 81.5 | element 2 |
| 4 | 223.597 | 0.55 | air |  |
| 5 | 56.551 | 10.42 | 1.497 / 81.5 | element 3 |
| 6 | 799.841 | 3.59 | 1.77047 / 29.7 | element 4 |
| 7 | 33.661 | 1.89 | air |  |
| 8 | 40.413 | 10.28 | 1.497 / 81.5 | element 5 |
| 9 | -185.049 | 1.9 | 1.77047 / 29.7 | element 6 |
| 10 | 798.092 | 3.38 | air |  |
| 11 | infinity | 2.45 | air | stop |
| 12 | infinity | 1.35 | 1.618 / 63.4 | element 7 |
| 13 | 38.615 | 24.03 | air |  |
| 14 | 157.599 | 1.25 | 1.92286 / 20.9 | element 8 |
| 15 | 47.803 | 4.6 | 1.804 / 46.5 | element 9 |
| 16 | -142.411 | 1.8 | air |  |
| 17 | -295.214 | 2.08 | 1.92286 / 20.9 | element 10 |
| 18 | -73.431 | 0.97 | air |  |
| 19 | -88.195 | 1 | 1.91082 / 35.3 | element 11 |
| 20 | 54.928 | 3.89 | air |  |
| 21 | 40.006 | 9.01 | 1.60311 / 60.6 | element 12 |
| 22 | -50.592 | 1.5 | 1.84666 / 23.8 | element 13 |
| 23 | 797.299 | 4.02 | air |  |
| 24 | 197.831 | 6.5 | 2.00069 / 25.5 | element 14 |
| 25 | -52.908 | 1.5 | air |  |
| 26 | -59.824 | 1.6 | 1.65844 / 50.9 | element 15 |
| 27 | 31.679 | 7.95 | 1.80518 / 25.5 | element 16 |
| 28 | 207.181 | 8.55 | air |  |
| 29 | -28.564 | 1.6 | 1.58913 / 61.1 | element 17 |
| 30 | -50.386 | 12.63 | air |  |
| 31 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.95 | mm | 0.524 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.42 | mm | 0.0655 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, back focus, focal length.
