# Camera lens, 12 elements, 293.998 mm, f/3.73

- lens: US9395520B2/example-7
- source: US9395520B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.998
- f_number: 3.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 12 elements with spherical surfaces only. The focal length
is 293.998 mm at f/3.73.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.94 | 7.5 | 1.497 / 81.54 | element 1 |
| 2 | -594.912 | 0.3 | air |  |
| 3 | 84.134 | 12 | 1.497 / 81.54 | element 2 |
| 4 | -376.138 | 0.5 | air |  |
| 5 | -435.916 | 3.5 | 1.883 / 40.76 | element 3 |
| 6 | 571.205 | 43.11 | air |  |
| 7 | 54.718 | 2.5 | 1.8402 / 33.38 | element 4 |
| 8 | 35.511 | 9.24 | 1.497 / 81.54 | element 5 |
| 9 | 113.892 | 7 | air |  |
| 10 | infinity | 3.5 | air | stop |
| 11 | 204.348 | 5.98 | 1.8081 / 22.76 | element 6 |
| 12 | -112.102 | 2.57 | 1.883 / 40.76 | element 7 |
| 13 | 50.433 | 15 | air |  |
| 14 | 55.276 | 5.39 | 1.497 / 81.54 | element 8 |
| 15 | -447.25 | 2 | air |  |
| 16 | 80 | 2 | 1.54711 / 53 | element 9 |
| 17 | 32.225 | 4 | 1.85818 / 27.52 | element 10 |
| 18 | 36.616 | 5.209 | air |  |
| 19 | -570.008 | 1 | 1.497 / 81.55 | element 11 |
| 20 | 34.412 | 52.046 | air |  |
| 21 | 77.042 | 4.5 | 1.497 / 81.55 | element 12 |
| 22 | -77.403 | 34.738974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.998 | mm | 1.18 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.733 | mm | 0.147 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
