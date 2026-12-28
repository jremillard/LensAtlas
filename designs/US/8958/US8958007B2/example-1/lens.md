# Zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8

- lens: US8958007B2/example-1
- source: US8958007B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 50
- f_number: 3.6 to 5.8
- half_field_deg: 36.44 to 15.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 18.5 to 50 mm at f/3.6
to 5.8, with a half field of 36.44 to 15.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 35.06 | 2.66 | 1.74 | 37.79 |
| 2 | 31.23 | 4.44 | 23.63 | 12.95 | 3 | 1.39 | 50.64 |
| 3 | 50 | 5.8 | 15.28 | 1.27 | 3.52 | 0.88 | 69.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.849 | 3.3 | 1.51633 / 64.1 | element 1 |
| 2 | -596.7 | 0.5 | air |  |
| 3 | 37.034 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 16.733 | 7.18 | air |  |
| 5 | 187.93 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 24.15 | 4.68 | air |  |
| 7 | 24.542 | 3.2 | 1.78472 / 25.7 | element 4 |
| 8 | 47.138 | d8 | air |  |
| 9 | 71.775 | 2 | 1.48749 / 70.2 | element 5 |
| 10 | -154.298 | d10 | air |  |
| 11 | -32.928 | 0.9 | 1.7725 / 49.6 | element 6 |
| 12 | -218.827 | d12 | air |  |
| 13 | 25.357 | 2.8 | 1.60311 / 60.6 | element 7 |
| 14 | -61.937 | 1.04 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 17.813 | 2.5 | 1.62299 / 58.2 | element 8 |
| 17 | 51.6 | 3.12 | air |  |
| 18 | -84.742 | 0.7 | 1.738 / 32.3 | element 9 |
| 19 | 18.328 | 2.46 | air |  |
| 20 | 44.289 | 2.5 | 1.58313 / 59.4 | element 10, asphere |
| 21 | -34.47 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -3.6271E-05 | 1.40293E-08 | -3.64554E-09 | 4.3702E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.79 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 31.23 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.64 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.63 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.91 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.28 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.0022): the printed height is that without distortion.
