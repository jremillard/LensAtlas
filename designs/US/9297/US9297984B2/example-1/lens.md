# Telephoto lens, 17 elements, 293.568 mm, f/4.06

- lens: US9297984B2/example-1
- source: US9297984B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.568
- f_number: 4.06
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus using the same". It has 17 elements with spherical surfaces only. The focal length is
293.568 mm at f/4.06, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.985 | 6.746 | 1.48749 / 70.23 | element 1 |
| 2 | 833.805 | 6.5 | air |  |
| 3 | 56.824 | 13.5 | 1.497 / 81.54 | element 2 |
| 4 | -18692.587 | 0.1 | air |  |
| 5 | 2292.831 | 2 | 1.83481 / 42.71 | element 3 |
| 6 | 194.055 | 22 | air |  |
| 7 | 58.436 | 2 | 1.79952 / 42.22 | element 4 |
| 8 | 31.339 | 11.474 | 1.43875 / 94.93 | element 5 |
| 9 | -283.074 | 1.6 | air |  |
| 10 | 114.275 | 6.289 | 1.7552 / 27.51 | element 6 |
| 11 | -67.671 | 2 | 1.91082 / 35.25 | element 7 |
| 12 | 130.501 | 2.322 | air |  |
| 13 | -202.441 | 1.5 | 1.7859 / 44.2 | element 8 |
| 14 | 1233.704 | 16 | air |  |
| 15 | infinity | 6 | air | stop |
| 16 | 282.863 | 2.2 | 1.84666 / 23.78 | element 9 |
| 17 | -124.87 | 0.1 | air |  |
| 18 | -110.471 | 0.9 | 1.80139 / 45.45 | element 10 |
| 19 | 38.312 | 25.067 | air |  |
| 20 | 39.801 | 1 | 1.92286 / 18.9 | element 11 |
| 21 | 22.065 | 4.963 | 1.58267 / 46.42 | element 12 |
| 22 | -136.632 | 0.1 | air |  |
| 23 | infinity | 3 | air |  |
| 24 | 112.013 | 3 | 1.84666 / 23.78 | element 13 |
| 25 | -47.684 | 0.1 | air |  |
| 26 | -51.871 | 0.9 | 1.804 / 46.57 | element 14 |
| 27 | 24.988 | 5.044 | air |  |
| 28 | -37.965 | 0.8 | 1.6968 / 55.53 | element 15 |
| 29 | 77.357 | 3.3 | air |  |
| 30 | 95 | 3.393 | 1.72342 / 37.95 | element 16 |
| 31 | -82.082 | 0.1 | air |  |
| 32 | 55.512 | 5.5 | 1.51633 / 64.14 | element 17 |
| 33 | -51.01 | 39.187845 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.568 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.18 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
