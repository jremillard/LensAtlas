# Zoom lens, 17 elements, 82.4 to 388 mm, f/4.6 to 5.7

- lens: US8081390B2/example-4
- source: US8081390B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 388
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 17 elements with spherical surfaces only. The focal
length is 82.4 to 388 mm at f/4.6 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | not given | 2.1 | 19.7 | 4.21 | 44.33 | 28.57 | 44.505165 |
| 2 | 200 | 5.2 | not given | 47.91 | 10.87 | 13.04 | 30.88 | 18.11 | 68.416115 |
| 3 | 388 | 5.7 | not given | 70.18 | 1.66 | 22.25 | 32.19 | 3.6 | 81.625096 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.525 | 3.6 | 1.80518 / 25.4 | element 1 |
| 2 | 102.0845 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -305.2951 | 0.2 | air |  |
| 4 | 80.2939 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 156.1211 | d5 | air |  |
| 6 | 161.2325 | 3.8 | 1.80518 / 25.4 | element 4 |
| 7 | -76.8951 | 1.8 | 1.8061 / 40.9 | element 5 |
| 8 | 31.002 | 4 | air |  |
| 9 | 33.5194 | 1.7 | 1.64 / 60.1 | element 6 |
| 10 | 23.4523 | 6 | 1.80384 / 33.9 | element 7 |
| 11 | 55.056 | 5.2 | air |  |
| 12 | -47.9871 | 2 | 1.795 / 45.3 | element 8 |
| 13 | 265.2947 | d13 | air |  |
| 14 | 76.049 | 5.5 | 1.64 / 60.1 | element 9 |
| 15 | -51.9825 | 0.2 | air |  |
| 16 | 44.9819 | 5.2 | 1.49782 / 82.6 | element 10 |
| 17 | -78.7748 | 2 | 1.7725 / 49.6 | element 11 |
| 18 | 61.4549 | 2.5 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -26.1736 | 2.5 | 1.62041 / 60.3 | element 12 |
| 21 | -32.6385 | d21 | air |  |
| 22 | 180.5887 | 5.1 | 1.48749 / 70.5 | element 13 |
| 23 | -29.41 | 1.5 | 1.80518 / 25.4 | element 14 |
| 24 | -47.8428 | 0.2 | air |  |
| 25 | 60.3197 | 2.9 | 1.48749 / 70.5 | element 15 |
| 26 | -609.3087 | d26 | air |  |
| 27 | -245.3301 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 24.44 | 4 | 1.80518 / 25.4 | element 17 |
| 29 | 64.3269 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.51 | mm | 0.178 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.42 | mm | 0.274 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.63 | mm | 0.327 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
