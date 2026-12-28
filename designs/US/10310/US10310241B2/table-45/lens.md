# Zoom lens, 13 elements, 55.319 to 222.785 mm, f/4.1 to 6.35

- lens: US10310241B2/table-45
- source: US10310241B2
- example: Table 45, TABLE-US-00045 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.319 to 222.785
- f_number: 4.1 to 6.35
- half_field_deg: 14.9 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 55.319 to 222.785 mm at f/4.1 to 6.35, with a half
field of 14.9 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 55.319 | 4.1 | 14.9 | 4.4 | 39.945 | 40.22688 |
| 2 | 99.962 | 4.6 | 8.1 | 32.812 | 24.312 | 48.455416 |
| 3 | 222.785 | 6.35 | 3.6 | 48.147 | 2 | 77.772841 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.329 | 4.529 | 1.7725 / 49.6 | element 1 |
| 2 | 983.202 | 0.15 | air |  |
| 3 | 107.046 | 1.7 | 1.72047 / 34.71 | element 2 |
| 4 | 41.69 | 6.874 | 1.497 / 81.55 | element 3 |
| 5 | 156.582 | d5 | air |  |
| 6 | -541 | 1.2 | 1.788 / 47.37 | element 4 |
| 7 | 24.16 | 4.2 | 1.84666 / 23.78 | element 5 |
| 8 | 75.055 | 2.806 | air |  |
| 9 | -55.52 | 1.5 | 1.816 / 46.62 | element 6 |
| 10 | 551.971 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 109.153 | 4.056 | 1.618 / 63.33 | element 7 |
| 13 | -64.888 | 0.1 | air |  |
| 14 | 23.204 | 6.106 | 1.497 / 81.55 | element 8 |
| 15 | -44.037 | 1.2 | 1.85026 / 32.27 | element 9 |
| 16 | 58.912 | 16.952 | air |  |
| 17 | 75.831 | 3.45 | 1.834 / 37.16 | element 10 |
| 18 | -27.995 | 1.2 | 1.61772 / 49.81 | element 11 |
| 19 | -71.414 | 9.369 | air |  |
| 20 | -21.513 | 1.5 | 1.883 / 40.76 | element 12 |
| 21 | 59.394 | 0.2 | air |  |
| 22 | 51.421 | 2.633 | 1.60562 / 43.7 | element 13 |
| 23 | -50.348 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.319 | mm | 0.221 | printed | TABLE-US-00045 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.231 | mm | 0.161 | printed | TABLE-US-00045 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.9 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00045 or the text next to it |
| f_2 | focal length | position 2 | 99.962 | mm | 0.4 | printed | TABLE-US-00045 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.46 | mm | 0.194 | printed | TABLE-US-00045 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.1 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00045 or the text next to it |
| f_3 | focal length | position 3 | 222.785 | mm | 0.891 | printed | TABLE-US-00045 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.781 | mm | 0.311 | printed | TABLE-US-00045 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.6 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
