# Zoom lens, 10 elements, 6.9 to 12.61 mm, f/3.62 to 5.77

- lens: US8934176B2/example-11
- source: US8934176B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 12.61
- f_number: 3.62 to 5.77
- half_field_deg: 49.41 to 31.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 6.9
to 12.61 mm at f/3.62 to 5.77, with a half field of 49.41 to 31.98 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 |
|---|---|---|---|---|---|
| 1 | 6.9 | 3.62 | 49.415 | 11.9986 | 14.666247 |
| 2 | 9.5 | 4.52 | 39.805 | 5.7487 | 19.257633 |
| 3 | 12.61 | 5.77 | 31.985 | 1.6581 | 24.749446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.6582 | 1.8 | 1.76802 / 49.23 | element 1, asphere |
| 2 | 11.1606 | 10.6 | air | conic |
| 3 | -41.8065 | 3.2 | 1.76802 / 49.23 | element 2 |
| 4 | 17.5136 | 3.8 | air | asphere |
| 5 | 14.4408 | 2.3 | 1.92286 / 20.88 | element 3 |
| 6 | 23.094 | d6 | air |  |
| 7 | 13.219 | 1.5 | 1.755 / 52.32 | element 4 |
| 8 | 37.929 | 1.6 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 21.6826 | 6.5 | 1.49782 / 82.56 | element 5 |
| 11 | -9.3713 | 1 | 1.883 / 40.77 | element 6 |
| 12 | -50.0183 | 1.42 | air |  |
| 13 | 11.9486 | 1.2 | 1.90366 / 31.31 | element 7 |
| 14 | 7.9899 | 2.5 | 1.49782 / 82.56 | element 8 |
| 15 | -409.7597 | 1.25 | air |  |
| 16 | -5817.7134 | 1.8 | 1.49782 / 82.56 | element 9 |
| 17 | -17.31 | 0.4 | air |  |
| 18 | -13.7854 | 1.2 | 1.76802 / 49.23 | element 10 |
| 19 | -21.3255 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 10.2695 | 6.5208E-08 | 4.5111E-09 | 0 |
| 2 | -1.6591 | 0 | 0 | 0 |
| 4 | 1.738 | 1.5432E-04 | 3.8186E-07 | 0 |
| 19 | -22.6774 | -1.3542E-04 | 5.0739E-06 | -6.228E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.6644 | mm | 0.0587 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.415 deg, position 1 | 7.96 | mm | 0.159 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.2561 | mm | 0.077 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.805 deg, position 2 | 7.96 | mm | 0.159 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 12.61 | mm | 0.0504 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.7483 | mm | 0.099 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 31.985 deg, position 3 | 7.96 | mm | 0.159 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 7.31628), `ih_2` (calculated 7.71368): the printed height
  is that without distortion.
