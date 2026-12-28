# Telephoto lens, 15 elements, 295.915 mm, f/4.1

- lens: US9395520B2/example-5
- source: US9395520B2
- example: Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295.915
- f_number: 4.1
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 15 elements with spherical surfaces only. The focal length
is 295.915 mm at f/4.1, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.006 | 5.529 | 1.48749 / 70.23 | element 1 |
| 2 | -759.266 | 0.479 | air |  |
| 3 | 75.914 | 11.157 | 1.43875 / 94.93 | element 2 |
| 4 | -749.613 | 0.849 | air |  |
| 5 | -1141.99 | 1.958 | 1.883 / 40.76 | element 3 |
| 6 | 393.624 | 18.621 | air |  |
| 7 | 69.365 | 1.968 | 1.83481 / 42.71 | element 4 |
| 8 | 43.544 | 9.367 | 1.497 / 81.54 | element 5 |
| 9 | 346.336 | 20.517 | air |  |
| 10 | -251.866 | 3.284 | 1.74077 / 27.79 | element 6 |
| 11 | -72.652 | 1.902 | 1.65412 / 39.68 | element 7 |
| 12 | 309.545 | 8.777 | air |  |
| 13 | infinity | 7.438 | air | stop |
| 14 | 98.462 | 1.092 | 1.6779 / 50.72 | element 8 |
| 15 | 29.008 | 0 | air |  |
| 16 | 29.008 | 5.718 | 1.51633 / 64.14 | element 9 |
| 17 | -311.324 | 2.105 | air |  |
| 18 | 252.739 | 0.979 | 1.67003 / 47.23 | element 10 |
| 19 | 22.588 | 0 | air |  |
| 20 | 22.588 | 2.505 | 1.76182 / 26.52 | element 11 |
| 21 | 33.442 | 24.852 | air |  |
| 22 | 72.342 | 0.944 | 1.70154 / 41.24 | element 12 |
| 23 | 24.365 | 2.571 | 1.72825 / 28.46 | element 13 |
| 24 | 42.042 | 36.154 | air |  |
| 25 | 624.538 | 6.081 | 1.85026 / 32.27 | element 14 |
| 26 | -45.882 | 1.142 | 1.8081 / 22.76 | element 15 |
| 27 | -117.152 | 26.613623 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295.915 | mm | 1.18 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 26.611 | mm | 0.148 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
