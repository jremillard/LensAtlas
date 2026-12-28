# Camera lens, 9 elements, 85 mm, f/1.43

- lens: US8767319B2/example-3
- source: US8767319B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: 14.31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Inner-focus large-aperture
medium-telephoto lens system, imaging optical device, and digital appliance". It has 9 elements with
spherical surfaces only. The focal length is 85 mm at f/1.43, with a half field of 14.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.312 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.741 | 11.5 | 1.8042 / 46.5 | element 1 |
| 2 | 273.211 | 0.15 | air |  |
| 3 | 43.392 | 9 | 1.83481 / 42.7 | element 2 |
| 4 | 48.023 | 5.082 | air |  |
| 5 | 149.419 | 2 | 1.7552 / 27.5 | element 3 |
| 6 | 28.782 | 15.17 | air |  |
| 7 | 59.027 | 4 | 1.8042 / 46.5 | element 4 |
| 8 | 238.251 | 1.993 | air |  |
| 9 | infinity | 5.691 | air | stop |
| 10 | -42.444 | 1.5 | 1.7552 / 27.5 | element 5 |
| 11 | 72.53 | 3.793 | air |  |
| 12 | -149.425 | 2.08 | 1.90366 / 31.3 | element 6 |
| 13 | -65.596 | 0.15 | air |  |
| 14 | 67.405 | 6.8 | 1.8042 / 46.5 | element 7 |
| 15 | -60.737 | 2 | air |  |
| 16 | -89.123 | 1.2 | 1.62004 / 36.3 | element 8 |
| 17 | 51.566 | 3.622 | air |  |
| 18 | 105.138 | 10.7 | 1.834 / 37.4 | element 9 |
| 19 | -73.135 | 39.35282 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.352 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.312 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
