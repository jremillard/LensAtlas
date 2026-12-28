# Camera lens, 17 elements, 57.378 mm, f/2.5

- lens: US8699139B2/example-9
- source: US8699139B2
- example: Practical Example 9, TABLE-US-00010 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.378
- f_number: 2.5
- half_field_deg: 19.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 57.378 mm at f/2.5, with a half field of 19.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.216 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 706.051 | 11.2 | 1.5168 / 64.19 | element 1 |
| 2 | -904.832 | 0.1 | air |  |
| 3 | 197.289 | 5.4 | 1.497 / 81.6 | element 2 |
| 4 | 57.786 | 15 | air |  |
| 5 | 601.406 | 4.5 | 1.497 / 81.6 | element 3 |
| 6 | 81.135 | 13.381 | air |  |
| 7 | -188.618 | 5 | 1.497 / 81.6 | element 4 |
| 8 | 182.996 | 41.675 | air |  |
| 9 | 20989.467 | 4 | 1.64769 / 33.84 | element 5 |
| 10 | 125.006 | 2.56 | air |  |
| 11 | 130.05 | 15 | 1.63854 / 55.44 | element 6 |
| 12 | -111.579 | 53.438 | air |  |
| 13 | -94.505 | 3.8 | 1.63854 / 55.44 | element 7 |
| 14 | 167.256 | 3.496 | air |  |
| 15 | 224.553 | 10.641 | 1.497 / 81.6 | element 8 |
| 16 | -129.366 | 1.811 | air |  |
| 17 | 252.953 | 12 | 1.497 / 81.6 | element 9 |
| 18 | -108.487 | 94.453 | air |  |
| 19 | infinity | 4.5 | air | stop |
| 20 | -246.821 | 5 | 1.497 / 81.6 | element 10 |
| 21 | 94.905 | 3.173 | air |  |
| 22 | 91.857 | 11.593 | 1.80611 / 40.73 | element 11 |
| 23 | -1368.739 | 64.133 | air |  |
| 24 | -67.995 | 3.7 | 1.883 / 40.8 | element 12 |
| 25 | 165.718 | 2.109 | air |  |
| 26 | 153.074 | 10.135 | 1.497 / 81.6 | element 13 |
| 27 | -105.856 | 0.3 | air |  |
| 28 | 169.156 | 12 | 1.497 / 81.6 | element 14 |
| 29 | -99.856 | 0.3 | air |  |
| 30 | 286.174 | 3.5 | 1.8042 / 46.5 | element 15 |
| 31 | 71.348 | 4.452 | air |  |
| 32 | 85.509 | 12 | 1.497 / 81.6 | element 16 |
| 33 | -244.577 | 1 | air |  |
| 34 | 134.833 | 8.951 | 1.497 / 81.6 | element 17 |
| 35 | -291.926 | 19.466 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.378 | mm | 0.23 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.216 deg | 20 | mm | 0.4 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
