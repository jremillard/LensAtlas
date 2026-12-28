# Zoom lens, 17 elements, 55.36 to 293.95 mm, f/4.52 to 5.94

- lens: US8339713B2/example-2
- source: US8339713B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.36 to 293.95
- f_number: 4.52 to 5.94
- half_field_deg: 14.88 to 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 17 elements with spherical surfaces only. The focal
length is 55.36 to 293.95 mm at f/4.52 to 5.94, with a half field of 14.88 to 2.77 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.36 | 4.52 | 14.88 | 3.6 | 40.98 | 16.69 | 5.33 | 39.510261 |
| 2 | 132 | 4.89 | 6.09 | 42.65 | 24.63 | 17.27 | 4.31 | 45.480283 |
| 3 | 293.95 | 5.94 | 2.77 | 55.15 | 2.4 | 19.53 | 2 | 65.127464 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.3385 | 4.4 | 1.5168 / 64.11 | element 1 |
| 2 | -276.3385 | 0.2 | air |  |
| 3 | 73.0686 | 2 | 1.78472 / 25.68 | element 2 |
| 4 | 50.9075 | 8.2 | 1.497 / 81.54 | element 3 |
| 5 | 827.6476 | d5 | air |  |
| 6 | -234.1051 | 1.2 | 1.741 / 52.67 | element 4 |
| 7 | 20.2788 | 3.86 | 1.84666 / 23.78 | element 5 |
| 8 | 50.5632 | 3.4 | air |  |
| 9 | -63.6972 | 1.2 | 1.804 / 46.57 | element 6 |
| 10 | 118.8876 | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 59.3138 | 3.1 | 1.6968 / 55.52 | element 7 |
| 13 | -353.1505 | 0.2 | air |  |
| 14 | 79.2036 | 3.1 | 1.6968 / 55.52 | element 8 |
| 15 | -448.3938 | 0.2 | air |  |
| 16 | 46.2667 | 4.8 | 1.497 / 81.54 | element 9 |
| 17 | -56.5477 | 1.2 | 1.90366 / 31.27 | element 10 |
| 18 | 48.0065 | 0.2 | air |  |
| 19 | 30.0405 | 4.6 | 1.54675 / 64.19 | element 11 |
| 20 | -358.2365 | d20 | air |  |
| 21 | 370.5894 | 1.28 | 1.7725 / 49.61 | element 12 |
| 22 | 23.6184 | 1.55 | 2.00272 / 18.16 | element 13 |
| 23 | 30.8651 | d23 | air |  |
| 24 | 49.1161 | 4.5 | 1.64769 / 33.8 | element 14 |
| 25 | -23.266 | 1 | 1.74397 / 44.85 | element 15 |
| 26 | -60.2732 | 3.22 | air |  |
| 27 | -22.9694 | 4 | 1.48749 / 70.41 | element 16 |
| 28 | -15.4368 | 2 | 1.801 / 34.96 | element 17 |
| 29 | -31.1919 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.36 | mm | 0.221 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.53 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.88 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 132 | mm | 0.528 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.47 | mm | 0.182 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 293.95 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.15 | mm | 0.261 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
