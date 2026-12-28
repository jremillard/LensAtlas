# Camera lens, 12 elements, 82.45 mm, f/2.06

- lens: US11480774B2/example-1
- source: US11480774B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.45
- f_number: 2.06
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 12 elements with spherical surfaces only. The focal length is 82.45 mm at f/2.06,
with a half field of 14.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.175 | 3.19 | 1.60311 / 60.6 | element 1 |
| 2 | 2010.098 | 0.5 | air |  |
| 3 | 61.533 | 3.2 | 1.60311 / 60.6 | element 2 |
| 4 | 122.66 | 6.6 | air |  |
| 5 | 42.821 | 5.01 | 1.497 / 81.5 | element 3 |
| 6 | 272.642 | 7.5 | air |  |
| 7 | -147.348 | 1.3 | 1.68893 / 31.1 | element 4 |
| 8 | 37.962 | 4.9 | air |  |
| 9 | infinity | 2.86 | air | stop |
| 10 | 114.201 | 1.3 | 1.84666 / 23.8 | element 5 |
| 11 | 46.967 | 6.4 | 1.90043 / 37.4 | element 6 |
| 12 | -90.592 | 2.52 | air |  |
| 13 | -78.073 | 1.15 | 1.72047 / 34.7 | element 7 |
| 14 | 57.128 | 0.49 | air |  |
| 15 | 86.252 | 2.39 | 1.804 / 46.5 | element 8 |
| 16 | -333.048 | 2.22 | air |  |
| 17 | -284.806 | 2.58 | 1.92286 / 20.9 | element 9 |
| 18 | -51.857 | 0.85 | air |  |
| 19 | -57.965 | 0.94 | 1.834 / 37.2 | element 10 |
| 20 | 57.965 | 6.96 | air |  |
| 21 | 52.408 | 9.02 | 1.83481 / 42.7 | element 11 |
| 22 | -63.153 | 13.69 | air |  |
| 23 | -34.104 | 1.7 | 1.84666 / 23.8 | element 12 |
| 24 | -95.879 | 17.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.45 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.6 | mm | 0.0704 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.0856): the printed height is that without distortion.
