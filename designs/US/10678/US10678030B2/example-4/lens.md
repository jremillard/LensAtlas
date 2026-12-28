# Zoom lens, 16 elements, 68.7 to 294 mm, f/4.7 to 6.06

- lens: US10678030B2/example-4
- source: US10678030B2
- example: Example 4, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68.7 to 294
- f_number: 4.7 to 6.06
- half_field_deg: 11.87 to 2.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 68.7 to 294 mm at f/4.7 to 6.06, with a half field of 11.87 to 2.74 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 68.7 | 4.7 | 11.87 | 4 | 30.492 | 3.686 | 19.668 | 38.513594 |
| 2 | 100 | 4.73 | 8.04 | 30.052 | 24.393 | 4.454 | 18.899 | 38.71613 |
| 3 | 294 | 6.06 | 2.74 | 63.492 | 2 | 2.923 | 20.43 | 64.518144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.5193 | 5.542 | 1.5168 / 63.88 | element 1 |
| 2 | -366.1796 | 0.2 | air |  |
| 3 | 90.4094 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 37.8518 | 7.229 | 1.5168 / 63.88 | element 3 |
| 5 | 144.7539 | d5 | air |  |
| 6 | -163.5053 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 20.5835 | 3.475 | 1.80518 / 25.45 | element 5 |
| 8 | 48.1602 | 2.598 | air |  |
| 9 | -47.4086 | 1 | 1.7725 / 49.62 | element 6 |
| 10 | 4634.357 | d10 | air |  |
| 11 | 57.6094 | 3.843 | 1.58913 / 61.22 | element 7 |
| 12 | -66.7307 | 0.2 | air |  |
| 13 | 36.4629 | 4.709 | 1.48749 / 70.31 | element 8 |
| 14 | -48.7603 | 1 | 1.801 / 34.92 | element 9 |
| 15 | 206.1449 | 1.786 | air |  |
| 16 | infinity | 16.497 | air | stop |
| 17 | 55.1101 | 1 | 1.801 / 34.92 | element 10 |
| 18 | 19.3181 | 4.785 | 1.48749 / 70.31 | element 11 |
| 19 | -100.3387 | 0.2 | air |  |
| 20 | 26.0254 | 2.707 | 1.62004 / 36.4 | element 12 |
| 21 | 57.5286 | d21 | air |  |
| 22 | -201.997 | 3.376 | 1.64769 / 33.73 | element 13 |
| 23 | -22.7237 | 1 | 1.56883 / 56 | element 14 |
| 24 | 29.2295 | 1.172 | air |  |
| 25 | 34.9681 | 1 | 1.79952 / 42.09 | element 15 |
| 26 | 26.1166 | d26 | air |  |
| 27 | 39.9439 | 2.135 | 1.62004 / 36.4 | element 16 |
| 28 | 60 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.7 | mm | 0.275 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.87 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.72 | mm | 0.155 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.04 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.52 | mm | 0.258 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.74 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
