# Zoom lens, 19 elements, 119.18 to 177.38 mm, f/3.95 to 5.89

- lens: US10254519B2/example-6
- source: US10254519B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 119.18 to 177.38
- f_number: 3.95 to 5.89
- half_field_deg: 10.27 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 19 elements with spherical surfaces
only. The focal length is 119.18 to 177.38 mm at f/3.95 to 5.89, with a half field of 10.27 to 6.83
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

| position | focal length | F-number | half field (deg) | d25 | d29 | d32 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 119.18 | 3.95 | 10.27 | 34.553 | 2 | 18.08 | 38.523127 |
| 2 | 177.38 | 5.89 | 6.83 | 2 | 9.14 | 3.422 | 78.599726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.85026 / 32.35 | element 1 |
| 2 | 56.8883 | 1.649 | air |  |
| 3 | 124.9181 | 4.379 | 1.603 / 65.44 | element 2 |
| 4 | -127.8506 | 0.2 | air |  |
| 5 | 171.7477 | 2.744 | 1.6968 / 55.52 | element 3 |
| 6 | 840.2199 | 0.2 | air |  |
| 7 | 46.5273 | 6.562 | 1.58913 / 61.22 | element 4 |
| 8 | -246.7529 | 1.225 | air |  |
| 9 | -170.8435 | 1 | 1.7495 / 35.25 | element 5 |
| 10 | 64.7889 | 3.527 | air |  |
| 11 | -252.2897 | 4.446 | 1.84666 / 23.78 | element 6 |
| 12 | -44.8697 | 1 | 1.61772 / 49.81 | element 7 |
| 13 | -294.6484 | 21.864 | air |  |
| 14 | infinity | 11.373 | air | stop |
| 15 | infinity | 3.92 | 1.713 / 53.96 | element 8 |
| 16 | -57.5145 | 0.2 | air |  |
| 17 | -133.5302 | 1 | 1.7495 / 35.25 | element 9 |
| 18 | 26.3766 | 7.203 | 1.72916 / 54.61 | element 10 |
| 19 | -110.0333 | 1 | air |  |
| 20 | -305.2666 | 1 | 1.8061 / 40.97 | element 11 |
| 21 | 23.4577 | 5.326 | 1.80518 / 25.45 | element 12 |
| 22 | 79.5177 | 6.154 | air |  |
| 23 | -36.1917 | 1 | 1.56883 / 56 | element 13 |
| 24 | -90.6448 | 2.774 | 1.84666 / 23.78 | element 14 |
| 25 | -60.2418 | d25 | air |  |
| 26 | 85.1915 | 7.561 | 1.5168 / 63.88 | element 15 |
| 27 | -167.467 | 0.2 | air |  |
| 28 | 99.8163 | 6.384 | 1.48749 / 70.31 | element 16 |
| 29 | -243.9644 | d29 | air |  |
| 30 | 69.8943 | 8.734 | 1.48749 / 70.31 | element 17 |
| 31 | -95.2187 | 5.94 | 1.84666 / 23.78 | element 18 |
| 32 | 516.9219 | d32 | air |  |
| 33 | -267.7912 | 1 | 1.6968 / 55.52 | element 19 |
| 34 | 42.0797 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 119.18 | mm | 0.477 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 177.38 | mm | 0.71 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 78.6 | mm | 0.314 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
