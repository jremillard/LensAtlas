# Telephoto lens, 13 elements, 294.001 mm, f/4.08

- lens: US9519124B2/example-5
- source: US9519124B2
- example: Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.001
- f_number: 4.08
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 13 elements with spherical surfaces only. The focal length
is 294.001 mm at f/4.08, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.538 | 6 | 1.48749 / 70.23 | element 1 |
| 2 | 817.24 | 6.518 | air |  |
| 3 | 57.205 | 13 | 1.497 / 81.54 | element 2 |
| 4 | 257.405 | 1.283 | air |  |
| 5 | 221.569 | 2 | 1.883 / 40.76 | element 3 |
| 6 | 121.524 | 22.702 | air |  |
| 7 | 65.565 | 1.31 | 1.7725 / 49.6 | element 4 |
| 8 | 34.985 | 10.5 | 1.43875 / 94.93 | element 5 |
| 9 | 4028.723 | 16.955 | air |  |
| 10 | infinity | 4 | air | stop |
| 11 | -95.863 | 4.9 | 1.74077 / 27.79 | element 6 |
| 12 | -46.063 | 2.2 | 1.883 / 40.76 | element 7 |
| 13 | -474.622 | 19.286 | air |  |
| 14 | 85.349 | 1.5 | 1.6779 / 50.72 | element 8 |
| 15 | 39.644 | 5.5 | 1.51633 / 64.14 | element 9 |
| 16 | -367.055 | 3 | air |  |
| 17 | 194.797 | 2.979 | 1.80518 / 25.42 | element 10 |
| 18 | 3169.526 | 2.5 | 1.72916 / 54.68 | element 11 |
| 19 | 31.18 | 30.963 | air |  |
| 20 | -136.382 | 6 | 1.84666 / 23.78 | element 12 |
| 21 | -23.343 | 2.5 | 1.8081 / 22.76 | element 13 |
| 22 | -67.243 | 42.471156 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.001 | mm | 1.18 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.469 | mm | 0.17 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.1536): the printed height may be that of the image sensor,
  or a rounded field angle.
