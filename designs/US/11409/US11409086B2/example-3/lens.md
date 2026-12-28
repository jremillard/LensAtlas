# Zoom lens, 16 elements, 51.6 to 242.99 mm, f/4.63 to 6.33

- lens: US11409086B2/example-3
- source: US11409086B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.6 to 242.99
- f_number: 4.63 to 6.33
- half_field_deg: 16.2 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 51.6 to 242.99 mm at f/4.63 to 6.33, with a half field
of 16.2 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.6 | 4.63 | 16.2 | 11.8 | 37.219 | 3.874 | 34.5 | 15.441 |
| 2 | 86.5 | 5.23 | 9.5 | 36.104 | 24.327 | 5.974 | 29.709 | 23.366 |
| 3 | 242.99 | 6.33 | 3.4 | 75.112 | 3 | 3 | 25.227 | 41.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.79135 | 4.163 | 1.5168 / 64.1 | element 1 |
| 2 | -21581.116 | 0.2 | air |  |
| 3 | 106.31189 | 2.3 | 1.60342 / 38 | element 2 |
| 4 | 40.99918 | 5.805 | 1.48749 / 70.3 | element 3 |
| 5 | 217.68087 | d5 | air |  |
| 6 | 116.23286 | 1.4 | 1.7859 / 44.2 | element 4 |
| 7 | 34.74553 | 2.7 | air |  |
| 8 | -36.5635 | 1.4 | 1.7859 / 44.2 | element 5 |
| 9 | 58.57482 | 2.025 | 1.94595 / 18 | element 6 |
| 10 | -215.47554 | d10 | air |  |
| 11 | 78.51586 | 4.305 | 1.497 / 81.6 | element 7 |
| 12 | -24.01014 | 1.3 | 2.001 / 29.1 | element 8 |
| 13 | -69.47425 | 0.1 | air |  |
| 14 | 37.52112 | 2.769 | 1.744 / 44.8 | element 9 |
| 15 | 356.77312 | 2 | air |  |
| 16 | infinity | 9.567 | air | stop |
| 17 | 66.52484 | 1.3 | 1.95 / 29.4 | element 10 |
| 18 | 29.40073 | 1.3 | air |  |
| 19 | 135.60665 | 2.35 | 1.79952 / 42.1 | element 11 |
| 20 | -56.95917 | 0.1 | air |  |
| 21 | 30.0865 | 2.35 | 1.62299 / 58.1 | element 12 |
| 22 | 114.10158 | d22 | air |  |
| 23 | 36.98 | 2.7 | 1.79504 / 28.7 | element 13 |
| 24 | -38.17047 | 1.4 | 1.8044 / 39.6 | element 14 |
| 25 | 21.71795 | d25 | air |  |
| 26 | -58 | 3.4 | 1.53172 / 48.8 | element 15 |
| 27 | -21.24736 | 0.598 | air |  |
| 28 | -27.04205 | 1.15 | 1.91082 / 35.2 | element 16 |
| 29 | -112.40885 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.441 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.2 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 86.5 | mm | 0.346 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.366 | mm | 0.0935 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.5 deg, position 2 | 14.5 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 242.99 | mm | 0.972 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.94 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.5 | mm | 0.29 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
