# Camera lens, 16 elements, 72.1 mm, f/4.68

- lens: US11314066B2/example-10
- source: US11314066B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: 4.68
- half_field_deg: 16.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 72.1 mm at f/4.68, with a half field of 16.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.1302 | 3.342 | 1.48749 / 70.32 | element 1 |
| 2 | -1748.8042 | 0.2 | air |  |
| 3 | 113.334 | 1.7 | 1.62004 / 36.4 | element 2 |
| 4 | 62.3111 | 8.286 | 1.497 / 81.73 | element 3 |
| 5 | -790.8224 | 2 | air |  |
| 6 | 452.0591 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 41.1492 | 4.042 | air |  |
| 8 | 41.3304 | 3.091 | 1.68893 / 31.16 | element 5 |
| 9 | 98.8092 | 4.158 | air |  |
| 10 | -68.4923 | 1 | 1.7 / 48.1 | element 6 |
| 11 | 36.0772 | 3.318 | 1.80518 / 25.45 | element 7 |
| 12 | 117.8747 | 45.791 | air |  |
| 13 | 180.8711 | 3.54 | 1.804 / 46.6 | element 8 |
| 14 | -64.2101 | 0.2 | air |  |
| 15 | 40.7438 | 5.229 | 1.497 / 81.73 | element 9 |
| 16 | -52.5435 | 1.2 | 1.85026 / 32.35 | element 10 |
| 17 | 200.0407 | 1.376 | air |  |
| 18 | infinity | 29.471 | air | stop |
| 19 | 68.3281 | 1.2 | 1.71736 / 29.57 | element 11 |
| 20 | 20.1023 | 6 | 1.56732 / 42.58 | element 12 |
| 21 | -61.5874 | 2 | air |  |
| 22 | 188.7697 | 2.905 | 1.72825 / 28.38 | element 13 |
| 23 | -56.4394 | 0.719 | air |  |
| 24 | -72.6983 | 1 | 1.804 / 46.6 | element 14 |
| 25 | 30.93 | 16.057 | air |  |
| 26 | -22.2025 | 1.3 | 1.6968 / 55.52 | element 15 |
| 27 | -38.2594 | 0.2 | air |  |
| 28 | 95.0769 | 3.373 | 1.8061 / 40.97 | element 16 |
| 29 | -205.8129 | 38.319131 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.32 | mm | 0.153 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.93 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
