# Camera lens, 12 elements, 82.5 mm, f/2.06

- lens: US11480774B2/example-3
- source: US11480774B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.5
- f_number: 2.06
- half_field_deg: 14.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 12 elements with spherical surfaces only. The focal length is 82.5 mm at f/2.06,
with a half field of 14.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.246 | 5.05 | 1.618 / 63.4 | element 1 |
| 2 | -323.325 | 8.35 | air |  |
| 3 | 38.289 | 4.78 | 1.59522 / 67.7 | element 2 |
| 4 | 155.41 | 1.45 | air |  |
| 5 | -350.261 | 1.6 | 1.72047 / 34.7 | element 3 |
| 6 | 72.603 | 4.54 | air |  |
| 7 | 35.545 | 1.5 | 1.74077 / 27.8 | element 4 |
| 8 | 28.338 | 5.81 | air |  |
| 9 | infinity | 2.29 | air | stop |
| 10 | 261.773 | 1.3 | 1.76182 / 26.5 | element 5 |
| 11 | 57.934 | 3.42 | 1.83481 / 42.7 | element 6 |
| 12 | -113.211 | 2.29 | air |  |
| 13 | -131.68 | 1.15 | 1.74077 / 27.8 | element 7 |
| 14 | 40.684 | 0.57 | air |  |
| 15 | 57.027 | 2.03 | 2.001 / 29.1 | element 8 |
| 16 | 302.963 | 2.19 | air |  |
| 17 | -349.896 | 2.82 | 1.92286 / 20.9 | element 9 |
| 18 | -36.156 | 1 | 1.801 / 35 | element 10 |
| 19 | 54.226 | 9.74 | air |  |
| 20 | 52.403 | 8.81 | 1.7725 / 49.6 | element 11 |
| 21 | -64.021 | 14.7 | air |  |
| 22 | -37.641 | 1.75 | 1.84666 / 23.8 | element 12 |
| 23 | -112.295 | 14.92 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.5 | mm | 0.33 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.92 | mm | 0.0597 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.69 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 22.1608): the printed height is that without distortion.
