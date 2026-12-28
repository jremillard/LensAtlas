# Zoom lens, 16 elements, 51.51 to 242.88 mm, f/4.59 to 6.31

- lens: US11409086B2/example-2
- source: US11409086B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.51 to 242.88
- f_number: 4.59 to 6.31
- half_field_deg: 15.9 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 51.51 to 242.88 mm at f/4.59 to 6.31, with a half field
of 15.9 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.51 | 4.59 | 15.9 | 11.8 | 38.397 | 3.618 | 33.903 | 12.355 |
| 2 | 84.96 | 4.86 | 9.4 | 38.203 | 24.496 | 6.802 | 28.525 | 16.729 |
| 3 | 242.88 | 6.31 | 3.3 | 72.641 | 3 | 3 | 25.366 | 38.705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.8967 | 4.243 | 1.5168 / 64.1 | element 1 |
| 2 | -1137.6031 | 0.2 | air |  |
| 3 | 120.6727 | 2.3 | 1.60342 / 38 | element 2 |
| 4 | 42.5147 | 6.3 | 1.48749 / 70.3 | element 3 |
| 5 | 337.4342 | d5 | air |  |
| 6 | -92.8957 | 1.45 | 1.744 / 44.8 | element 4 |
| 7 | 62.4693 | 1.456 | air |  |
| 8 | -77.4838 | 1.45 | 1.79952 / 42.1 | element 5 |
| 9 | 30.8383 | 2.78 | 1.92286 / 20.9 | element 6 |
| 10 | 338.7158 | d10 | air |  |
| 11 | -904.0666 | 2.214 | 1.8061 / 41 | element 7 |
| 12 | -46.9925 | 0.1 | air |  |
| 13 | 44.2983 | 4.1 | 1.497 / 81.6 | element 8 |
| 14 | -29.1974 | 1.3 | 2.001 / 29.1 | element 9 |
| 15 | -197.751 | 2 | air |  |
| 16 | infinity | 15.5 | air | stop |
| 17 | 84.8992 | 1.3 | 1.85026 / 32.4 | element 10 |
| 18 | 48.6454 | 0.47 | air |  |
| 19 | 99.43 | 2.868 | 1.62299 / 58.1 | element 11 |
| 20 | -37.9933 | 0.1 | air |  |
| 21 | 61.3497 | 1.602 | 1.48749 / 70.3 | element 12 |
| 22 | 200 | d22 | air |  |
| 23 | 41.4938 | 2.75 | 1.79504 / 28.7 | element 13 |
| 24 | -39.9728 | 1.4 | 1.8044 / 39.6 | element 14 |
| 25 | 23.3674 | d25 | air |  |
| 26 | -52.3202 | 2.766 | 1.53172 / 48.8 | element 15 |
| 27 | -24.7888 | 0.609 | air |  |
| 28 | -27.8155 | 1.15 | 1.834 / 37.2 | element 16 |
| 29 | -121.0438 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.51 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.355 | mm | 0.0494 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.9 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 84.96 | mm | 0.34 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.729 | mm | 0.0669 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.4 deg, position 2 | 14.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 242.88 | mm | 0.972 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.705 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.3 deg, position 3 | 14.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
