# Zoom lens, 17 elements, 110.01 to 165.27 mm, f/3.85 to 5.79

- lens: US10254519B2/example-5
- source: US10254519B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 110.01 to 165.27
- f_number: 3.85 to 5.79
- half_field_deg: 11.36 to 7.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 17 elements with spherical surfaces
only. The focal length is 110.01 to 165.27 mm at f/3.85 to 5.79, with a half field of 11.36 to 7.36
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d20 | d26 | d30 |
|---|---|---|---|---|---|---|
| 1 | 110.01 | 3.85 | 11.36 | 30.204 | 16.382 | 38.527645 |
| 2 | 165.27 | 5.79 | 7.36 | 2.79 | 2.997 | 79.336366 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.383 | 1.67 / 57.35 | element 1 |
| 2 | -120.3492 | 0.2 | air |  |
| 3 | 123.8392 | 8.775 | 1.603 / 65.44 | element 2 |
| 4 | -57.5144 | 1 | 1.80518 / 25.45 | element 3 |
| 5 | -2068.4328 | 0.2 | air |  |
| 6 | 59.4372 | 5.265 | 1.744 / 44.81 | element 4 |
| 7 | 346.5097 | 3.227 | air |  |
| 8 | -73.6296 | 1 | 1.618 / 63.34 | element 5 |
| 9 | 58.0987 | 2.119 | air |  |
| 10 | 803.3224 | 4.248 | 1.84666 / 23.78 | element 6 |
| 11 | -56.0849 | 0.254 | air |  |
| 12 | -117.3915 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 71.0633 | 25.519 | air |  |
| 14 | 206.0658 | 6.366 | 1.603 / 65.44 | element 8 |
| 15 | -22.2088 | 2.54 | 1.85026 / 32.35 | element 9 |
| 16 | -33.7361 | 1 | air |  |
| 17 | infinity | 3.484 | air | stop |
| 18 | -38.6007 | 3.316 | 1.84666 / 23.78 | element 10 |
| 19 | -23.0383 | 1 | 1.65844 / 50.84 | element 11 |
| 20 | 77.7892 | d20 | air |  |
| 21 | 70.166 | 7.673 | 1.59319 / 67.9 | element 12 |
| 22 | -27.8116 | 1 | 1.62588 / 35.72 | element 13 |
| 23 | -118.2774 | 2.629 | air |  |
| 24 | 89.1486 | 10.125 | 1.65844 / 50.84 | element 14 |
| 25 | -41.4146 | 1 | 1.834 / 37.18 | element 15 |
| 26 | -199.0265 | d26 | air |  |
| 27 | 29563.44 | 5.025 | 1.80518 / 25.45 | element 16 |
| 28 | -60.0038 | 3.335 | air |  |
| 29 | -49.7969 | 1 | 1.72342 / 38.03 | element 17 |
| 30 | 56.339 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 110.01 | mm | 0.44 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.53 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.36 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 165.27 | mm | 0.661 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 79.34 | mm | 0.317 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
