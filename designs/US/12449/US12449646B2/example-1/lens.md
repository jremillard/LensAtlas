# Telephoto lens, 17 elements, 130.98 mm, f/1.85

- lens: US12449646B2/example-1
- source: US12449646B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.98
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 17 elements with spherical surfaces only. The focal length is
130.98 mm at f/1.85, with a half field of 9.38 degrees.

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
| 1 | 76.412 | 7.34 | 1.84666 / 23.8 | element 1 |
| 2 | 213.413 | 0.18 | air |  |
| 3 | 66.92 | 8.15 | 1.497 / 81.5 | element 2 |
| 4 | 229.514 | 0.51 | air |  |
| 5 | 44.701 | 11.3 | 1.497 / 81.5 | element 3 |
| 6 | 281.899 | 1.98 | 1.77047 / 29.7 | element 4 |
| 7 | 33.027 | 4.18 | air |  |
| 8 | 55.707 | 9.03 | 1.497 / 81.5 | element 5 |
| 9 | -100.128 | 1.58 | 1.77047 / 29.7 | element 6 |
| 10 | 4662.497 | 2.47 | air |  |
| 11 | infinity | 2.47 | air | stop |
| 12 | 1897.391 | 1.36 | 1.618 / 63.4 | element 7 |
| 13 | 40.127 | 24.4 | air |  |
| 14 | 163.663 | 1.09 | 1.92286 / 20.9 | element 8 |
| 15 | 35.445 | 5.47 | 1.804 / 46.5 | element 9 |
| 16 | -151.559 | 1.79 | air |  |
| 17 | -456.177 | 1.66 | 1.92286 / 20.9 | element 10 |
| 18 | -112.728 | 0.49 | air |  |
| 19 | -181.567 | 1 | 1.90043 / 37.4 | element 11 |
| 20 | 60.351 | 1.95 | air |  |
| 21 | 46.245 | 6.03 | 1.60311 / 60.6 | element 12 |
| 22 | -57.425 | 1.12 | 1.85025 / 30.1 | element 13 |
| 23 | 795.125 | 8.37 | air |  |
| 24 | 200.726 | 6.27 | 2.00069 / 25.5 | element 14 |
| 25 | -51.399 | 0.24 | air |  |
| 26 | -67.989 | 1.34 | 1.70154 / 41.2 | element 15 |
| 27 | 26.381 | 8.87 | 1.7847 / 26.3 | element 16 |
| 28 | 618.647 | 8.59 | air |  |
| 29 | -34.376 | 1.35 | 1.497 / 81.5 | element 17 |
| 30 | -143.287 | 15.66 | air |  |
| 31 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.98 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.45 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 17.3697): printed BF 17.45 is the table distance to the image
  plane (15.66+1.5/1.51633+0.8); the paraxial focus of the rounded prescription is 17.37.
