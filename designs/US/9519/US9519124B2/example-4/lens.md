# Telephoto lens, 18 elements, 293.997 mm, f/4.08

- lens: US9519124B2/example-4
- source: US9519124B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.997
- f_number: 4.08
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 18 elements with spherical surfaces only. The focal length
is 293.997 mm at f/4.08, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.204 | 6.5 | 1.48749 / 70.23 | element 1 |
| 2 | 9652.008 | 8.7 | air |  |
| 3 | 63 | 12 | 1.48749 / 70.23 | element 2 |
| 4 | 3218.044 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 235.889 | 26.2 | air |  |
| 6 | 61.098 | 2 | 1.8044 / 39.59 | element 4 |
| 7 | 35.228 | 10 | 1.43875 / 94.93 | element 5 |
| 8 | 627.672 | 1.15 | air |  |
| 9 | 43.917 | 7.3 | 1.43875 / 94.93 | element 6 |
| 10 | -180.158 | 2 | 1.755 / 52.32 | element 7 |
| 11 | 54.327 | 4.1 | air |  |
| 12 | 1178.201 | 3.5 | 1.84666 / 23.78 | element 8 |
| 13 | -236.625 | 12.2 | air |  |
| 14 | infinity | 9.501 | air | stop |
| 15 | 373.021 | 2.2 | 1.84666 / 23.78 | element 9 |
| 16 | -431.226 | 0.1 | air |  |
| 17 | -431.226 | 0.9 | 1.755 / 52.32 | element 10 |
| 18 | 28.506 | 16.859 | air |  |
| 19 | 26.482 | 1 | 1.92286 / 18.9 | element 11 |
| 20 | 20.008 | 4.9 | 1.57135 / 52.95 | element 12 |
| 21 | 49.324 | 3 | air |  |
| 22 | 550.613 | 3.3 | 1.84666 / 23.78 | element 13 |
| 23 | -28.366 | 0.1 | air |  |
| 24 | -28.366 | 0.9 | 1.7725 / 49.6 | element 14 |
| 25 | 35.172 | 3.848 | air |  |
| 26 | -44.584 | 0.8 | 1.72916 / 54.68 | element 15 |
| 27 | -505.483 | 3.3 | air |  |
| 28 | 92.99 | 5 | 1.6398 / 34.46 | element 16 |
| 29 | -41.237 | 13.53 | air |  |
| 30 | 80.683 | 8.1 | 1.53172 / 48.84 | element 17 |
| 31 | -41.265 | 1.5 | 1.92286 / 18.9 | element 18 |
| 32 | -101.115 | 32.898112 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.997 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.899 | mm | 0.147 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.1419): the printed height may be that of the image sensor,
  or a rounded field angle.
