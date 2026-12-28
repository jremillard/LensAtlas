# Zoom lens, 20 elements, 110.63 to 166.41 mm, f/3.78 to 5.69

- lens: US10254519B2/example-1
- source: US10254519B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 110.63 to 166.41
- f_number: 3.78 to 5.69
- half_field_deg: 11.27 to 7.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 20 elements with spherical surfaces
only. The focal length is 110.63 to 166.41 mm at f/3.78 to 5.69, with a half field of 11.27 to 7.29
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d25 | d32 | d36 |
|---|---|---|---|---|---|---|
| 1 | 110.63 | 3.78 | 11.27 | 27.546 | 12.291 | 38.788258 |
| 2 | 166.41 | 5.69 | 7.29 | 3.958 | 2.741 | 71.922969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.232 | 1.7725 / 49.62 | element 1 |
| 2 | -117.284 | 0.615 | air |  |
| 3 | 183.4691 | 5.431 | 1.603 / 65.44 | element 2 |
| 4 | -49.0947 | 1 | 1.84666 / 23.78 | element 3 |
| 5 | -781.7692 | 0.2 | air |  |
| 6 | 53.0162 | 3.922 | 1.7725 / 49.62 | element 4 |
| 7 | 241.4189 | 3 | air |  |
| 8 | -74.2911 | 1 | 1.603 / 65.44 | element 5 |
| 9 | 59.8555 | 1.791 | air |  |
| 10 | -2925.1885 | 3.681 | 1.84666 / 23.78 | element 6 |
| 11 | -53.9778 | 0.754 | air |  |
| 12 | -111.1262 | 1 | 1.71999 / 50.27 | element 7 |
| 13 | 63.084 | 20.266 | air |  |
| 14 | infinity | 8.658 | air | stop |
| 15 | 139.6294 | 3.997 | 1.58913 / 61.22 | element 8 |
| 16 | -57.1874 | 0.2 | air |  |
| 17 | 108.0583 | 4.171 | 1.60311 / 60.69 | element 9 |
| 18 | -55.6665 | 1 | 1.85026 / 32.35 | element 10 |
| 19 | -100.8644 | 2.003 | air |  |
| 20 | -301.4327 | 1 | 1.804 / 46.6 | element 11 |
| 21 | 20.9724 | 4.749 | 1.7552 / 27.57 | element 12 |
| 22 | 66.4034 | 4.908 | air |  |
| 23 | -43.866 | 2.28 | 1.84666 / 23.78 | element 13 |
| 24 | -40.8133 | 1 | 1.8061 / 40.97 | element 14 |
| 25 | -765.3278 | d25 | air |  |
| 26 | 102.9356 | 6 | 1.6968 / 55.52 | element 15 |
| 27 | -102.5453 | 0.2 | air |  |
| 28 | 85.7151 | 9 | 1.603 / 65.44 | element 16 |
| 29 | -41.4295 | 1 | 1.84666 / 23.78 | element 17 |
| 30 | -246.1076 | 0.2 | air |  |
| 31 | 119.0023 | 4.065 | 1.7495 / 35.25 | element 18 |
| 32 | 468.9658 | d32 | air |  |
| 33 | 192.6932 | 7.78 | 1.84666 / 23.78 | element 19 |
| 34 | -58.8364 | 1.817 | air |  |
| 35 | -52.9154 | 1 | 1.801 / 34.92 | element 20 |
| 36 | 40.535 | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 110.63 | mm | 0.443 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.79 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.27 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 166.41 | mm | 0.666 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.93 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
