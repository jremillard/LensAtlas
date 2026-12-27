# Zoom lens, 14 elements, 22.7 to 67.9 mm, f/3.03

- lens: US11347035B2/example-8
- source: US11347035B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 3.03
- half_field_deg: 45.52 to 16.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements with
spherical surfaces only. The focal length is 22.7 to 67.9 mm at f/3.03, with a half field of 45.52
to 16.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 3.03 | 45.52 | 64.883 | 2.2 | 20.035 | 2.03 | 4.601 | 7.862 | 16.195297 |
| 2 | 50 | 3 | 22.98 | 10.266 | 12.775 | 8.462 | 3.706 | 9.046 | 17.178 | 23.372369 |
| 3 | 67.9 | 3.03 | 16.81 | 5.946 | 27.038 | 6.571 | 4.816 | 14.467 | 5.159 | 32.674274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 28.0269 | 12.424 | air |  |
| 3 | 154.1167 | 2.1 | 1.59349 / 67 | element 2 |
| 4 | 32.5416 | 6.969 | 2.00069 / 25.46 | element 3 |
| 5 | 61.8764 | d5 | air |  |
| 6 | 175.0869 | 5.997 | 1.816 / 46.59 | element 4 |
| 7 | -52.8034 | 1.5 | 1.85 / 27.03 | element 5 |
| 8 | -204.9882 | 1 | air |  |
| 9 | 45.286 | 1.5 | 1.80518 / 25.45 | element 6 |
| 10 | 26.6188 | 11.527 | 1.603 / 65.44 | element 7 |
| 11 | -76.6492 | d11 | air |  |
| 12 | infinity | 2.465 | air | stop |
| 13 | -64.5009 | 1.3 | 1.90265 / 35.72 | element 8 |
| 14 | -217.6883 | 0.2 | air |  |
| 15 | -214.1041 | 1.3 | 1.6727 / 32.18 | element 9 |
| 16 | 26.6878 | 6.4 | 1.80809 / 22.74 | element 10 |
| 17 | 502.6822 | d17 | air |  |
| 18 | 65.6282 | 5 | 1.48749 / 70.32 | element 11 |
| 19 | -65.3105 | d19 | air |  |
| 20 | -52.0851 | 1.3 | 1.84666 / 23.8 | element 12 |
| 21 | -201.9547 | d21 | air |  |
| 22 | 185 | 5.3 | 1.58913 / 61.15 | element 13 |
| 23 | -50.5905 | d23 | air |  |
| 24 | -27.3977 | 1.5 | 1.58913 / 61.15 | element 14 |
| 25 | -49.4756 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.2 | mm | 0.0648 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.52 deg, position 1 | 19.3 | mm | 0.386 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.37 | mm | 0.0935 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.67 | mm | 0.131 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
