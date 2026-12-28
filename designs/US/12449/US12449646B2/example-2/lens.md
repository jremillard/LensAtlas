# Telephoto lens, 17 elements, 130.88 mm, f/1.85

- lens: US12449646B2/example-2
- source: US12449646B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.88
- f_number: 1.85
- half_field_deg: 9.39
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 17 elements with spherical surfaces only. The focal length is
130.88 mm at f/1.85, with a half field of 9.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.578 | 7.36 | 1.84666 / 23.8 | element 1 |
| 2 | 220.228 | 0.18 | air |  |
| 3 | 68.777 | 7.87 | 1.497 / 81.5 | element 2 |
| 4 | 233.411 | 0.2 | air |  |
| 5 | 43.359 | 11.52 | 1.497 / 81.5 | element 3 |
| 6 | 234.472 | 1.97 | 1.77047 / 29.7 | element 4 |
| 7 | 32.656 | 3.99 | air |  |
| 8 | 52.867 | 9.51 | 1.497 / 81.5 | element 5 |
| 9 | -92.081 | 1.55 | 1.77047 / 29.7 | element 6 |
| 10 | 14913.98 | 2.35 | air |  |
| 11 | infinity | 2.33 | air | stop |
| 12 | -6588.904 | 1.31 | 1.618 / 63.4 | element 7 |
| 13 | 37.972 | 21.92 | air |  |
| 14 | 116.582 | 1.04 | 1.92286 / 20.9 | element 8 |
| 15 | 37.606 | 5.88 | 1.804 / 46.5 | element 9 |
| 16 | -89.69 | 1.73 | air |  |
| 17 | -134.294 | 1.68 | 1.92286 / 20.9 | element 10 |
| 18 | -69.108 | 0.27 | air |  |
| 19 | -96.497 | 0.93 | 1.91082 / 35.3 | element 11 |
| 20 | 46.234 | 1.91 | air |  |
| 21 | 40.954 | 7.17 | 1.62299 / 58.2 | element 12 |
| 22 | -28.195 | 1.1 | 1.85025 / 30.1 | element 13 |
| 23 | -288.205 | 8.98 | air |  |
| 24 | 194.608 | 5.2 | 2.00069 / 25.5 | element 14 |
| 25 | -48.82 | 0.29 | air |  |
| 26 | -92.179 | 1.33 | 1.6968 / 55.5 | element 15 |
| 27 | 27.408 | 6.89 | 1.7847 / 26.3 | element 16 |
| 28 | 139.643 | 8.44 | air |  |
| 29 | -28.96 | 1.35 | 1.497 / 81.5 | element 17 |
| 30 | -84.097 | 15.68 | air |  |
| 31 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.88 | mm | 0.524 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.48 | mm | 0.0699 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.39 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
