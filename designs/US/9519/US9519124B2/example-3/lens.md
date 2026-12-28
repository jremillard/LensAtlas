# Telephoto lens, 16 elements, 293.995 mm, f/4.09

- lens: US9519124B2/example-3
- source: US9519124B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.995
- f_number: 4.09
- half_field_deg: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 16 elements with spherical surfaces only. The focal length
is 293.995 mm at f/4.09, with a half field of 2.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.359 | 11 | 1.56384 / 60.67 | element 1 |
| 2 | 496.674 | 2 | 1.804 / 46.57 | element 2 |
| 3 | 230.397 | 45.646 | air |  |
| 4 | 80.537 | 2 | 1.8044 / 39.59 | element 3 |
| 5 | 46.639 | 10 | 1.43875 / 94.93 | element 4 |
| 6 | -6216.208 | 1 | air |  |
| 7 | 48.292 | 10.2 | 1.43875 / 94.93 | element 5 |
| 8 | -125.888 | 2 | 1.7725 / 49.6 | element 6 |
| 9 | 77.753 | 7.28 | air |  |
| 10 | 124.265 | 3.3 | 1.80518 / 25.42 | element 7 |
| 11 | 381.882 | 18.441 | air |  |
| 12 | infinity | 11.453 | air | stop |
| 13 | 416.644 | 2.6 | 1.834 / 37.16 | element 8 |
| 14 | -108.782 | 0.1 | air |  |
| 15 | -108.782 | 0.9 | 1.755 / 52.32 | element 9 |
| 16 | 32.799 | 21.439 | air |  |
| 17 | 34.015 | 1 | 1.84666 / 23.78 | element 10 |
| 18 | 26.729 | 5.5 | 1.48749 / 70.23 | element 11 |
| 19 | -122.308 | 4.3 | air |  |
| 20 | 127.546 | 3.6 | 1.84666 / 23.78 | element 12 |
| 21 | -41.985 | 0.1 | air |  |
| 22 | -41.985 | 0.9 | 1.7725 / 49.6 | element 13 |
| 23 | 24.3 | 4.242 | air |  |
| 24 | -56.817 | 0.8 | 1.762 / 40.1 | element 14 |
| 25 | 133.001 | 3.3 | air |  |
| 26 | 64.75 | 5.5 | 1.59522 / 67.74 | element 15 |
| 27 | -68.082 | 1.78 | air |  |
| 28 | 40.392 | 5 | 1.64 / 60.08 | element 16 |
| 29 | 118.421 | 43.203973 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.995 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 43.2 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.2 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
