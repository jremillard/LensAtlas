# Camera lens, 17 elements, 48.278 mm, f/2.5

- lens: US8699139B2/example-11
- source: US8699139B2
- example: Practical Example 11, TABLE-US-00012 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.278
- f_number: 2.5
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 48.278 mm at f/2.5, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.501 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 317.814 | 11.2 | 1.5168 / 64.19 | element 1 |
| 2 | 15551.605 | 6.617 | air |  |
| 3 | 193.793 | 5.4 | 1.497 / 81.6 | element 2 |
| 4 | 64.65 | 17.135 | air |  |
| 5 | 652.169 | 4.5 | 1.497 / 81.6 | element 3 |
| 6 | 67.05 | 30.905 | air |  |
| 7 | -293.508 | 5 | 1.497 / 81.6 | element 4 |
| 8 | 197.781 | 48.456 | air |  |
| 9 | -1422.296 | 4 | 1.64769 / 33.84 | element 5 |
| 10 | 147.107 | 2.599 | air |  |
| 11 | 148.239 | 14.988 | 1.63854 / 55.44 | element 6 |
| 12 | -112.871 | 28.552 | air |  |
| 13 | -132.162 | 3.8 | 1.63854 / 55.44 | element 7 |
| 14 | 179.946 | 8.151 | air |  |
| 15 | 266.516 | 12 | 1.497 / 81.6 | element 8 |
| 16 | -205.666 | 2.113 | air |  |
| 17 | 291.013 | 8.848 | 1.497 / 81.6 | element 9 |
| 18 | -133.083 | 94.077 | air |  |
| 19 | infinity | 4.5 | air | stop |
| 20 | -148.387 | 5 | 1.497 / 81.6 | element 10 |
| 21 | 121.964 | 7.226 | air |  |
| 22 | 103.853 | 13.362 | 1.80611 / 40.73 | element 11 |
| 23 | -442.381 | 60.662 | air |  |
| 24 | -59.834 | 3.7 | 1.883 / 40.8 | element 12 |
| 25 | 252.894 | 2.196 | air |  |
| 26 | 225.122 | 11.645 | 1.497 / 81.6 | element 13 |
| 27 | -83.509 | 0.3 | air |  |
| 28 | 182.217 | 12 | 1.497 / 81.6 | element 14 |
| 29 | -94.293 | 0.3 | air |  |
| 30 | 269.442 | 3.5 | 1.8042 / 46.5 | element 15 |
| 31 | 67.356 | 2.902 | air |  |
| 32 | 74.603 | 12 | 1.497 / 81.6 | element 16 |
| 33 | -178.972 | 1 | air |  |
| 34 | 124.785 | 7.376 | 1.497 / 81.6 | element 17 |
| 35 | -4268.611 | 19.08 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.278 | mm | 0.193 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.501 deg | 20 | mm | 0.4 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
