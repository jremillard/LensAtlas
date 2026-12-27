# Wide-angle lens, 10 elements, 4.121 mm, f/1.8

- lens: US9638890B2/example-6
- source: US9638890B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.121
- f_number: 1.8
- half_field_deg: 49.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements with spherical surfaces only. The focal length is 4.121 mm at f/1.8, with a half
field of 49.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.11452 | 2.837 | 1.51633 / 64.14 | element 1 |
| 2 | 127.231 | 0.1 | air |  |
| 3 | 15.81414 | 1.253 | 1.84666 / 23.78 | element 2 |
| 4 | 5.60824 | 3.883 | air |  |
| 5 | -28.52275 | 3.977 | 1.6228 / 57.05 | element 3 |
| 6 | 7.17645 | 2.211 | air |  |
| 7 | 36.23205 | 3.01 | 1.618 / 63.33 | element 4 |
| 8 | 7.53791 | 4.294 | 1.8061 / 33.27 | element 5 |
| 9 | -18.38807 | 1.67 | air |  |
| 10 | infinity | 5.423 | air | stop |
| 11 | 228.45717 | 3.346 | 1.48749 / 70.24 | element 6 |
| 12 | -6.09012 | 0.8 | 1.84666 / 23.78 | element 7 |
| 13 | -13.17053 | 0.2 | air |  |
| 14 | 18.0038 | 2.865 | 1.71299 / 53.87 | element 8 |
| 15 | -25.24241 | 0.1 | air |  |
| 16 | 11.27333 | 0.81 | 1.90366 / 31.31 | element 9 |
| 17 | 5.88952 | 3.783 | 1.497 / 81.54 | element 10 |
| 18 | infinity | 5 | air |  |
| 19 | infinity | 0.9 | 1.51633 / 64.14 |  |
| 20 | infinity | 2.401 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.121 | mm | 0.0165 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.503 | mm | 0.026 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 10.5151). The patent means something else, or the number was misread.
