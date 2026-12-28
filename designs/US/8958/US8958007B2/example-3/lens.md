# Zoom lens, 10 elements, 17.5 to 54 mm, f/3.47 to 5.8

- lens: US8958007B2/example-3
- source: US8958007B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 54
- f_number: 3.47 to 5.8
- half_field_deg: 37.97 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 17.5 to 54 mm at f/3.47
to 5.8, with a half field of 37.97 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 3.47 | 37.97 | 38.74 | 2.82 | 0.82 | 3.03 | 36.59 |
| 2 | 32.05 | 4.38 | 23.08 | 13.3 | 2.85 | 0.79 | 2.8 | 51.53 |
| 3 | 54 | 5.8 | 14.2 | 1.1 | 2.89 | 0.75 | 2.45 | 73.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.299 | 3.3 | 1.48749 / 70.2 | element 1 |
| 2 | -415.242 | 0.5 | air |  |
| 3 | 41.824 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 17.578 | 7.6 | air |  |
| 5 | 157.833 | 1.2 | 1.804 / 46.6 | element 3 |
| 6 | 22.506 | 3.84 | air |  |
| 7 | 23.6 | 3.2 | 1.78472 / 25.7 | element 4 |
| 8 | 46.417 | d8 | air |  |
| 9 | 56.673 | 2 | 1.51633 / 64.1 | element 5 |
| 10 | -89.111 | d10 | air |  |
| 11 | -31.019 | 0.9 | 1.7725 / 49.6 | element 6 |
| 12 | 268.018 | d12 | air |  |
| 13 | 24.791 | 3 | 1.62299 / 58.2 | element 7 |
| 14 | -51.064 | 1.04 | air |  |
| 15 | infinity | 0.99 | air | stop |
| 16 | 16.606 | 2.5 | 1.60311 / 60.6 | element 8 |
| 17 | 42.631 | 2.78 | air |  |
| 18 | -85.541 | 0.7 | 1.738 / 32.3 | element 9 |
| 19 | 19.089 | d19 | air |  |
| 20 | 45.001 | 2.5 | 1.58313 / 59.4 | element 10, asphere |
| 21 | -35.174 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -4.33005E-05 | -4.58352E-08 | -2.40941E-09 | 2.2483E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.59 | mm | 0.146 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.97 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 32.05 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.53 | mm | 0.206 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.08 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.93 | mm | 0.296 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.2 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih_1` (calculated 12.9295): the printed height is that without distortion.
