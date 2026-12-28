# Zoom lens, 14 elements, 10.01 to 17.46 mm, f/4.12

- lens: US12360349B2/example-4
- source: US12360349B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.01 to 17.46
- f_number: 4.12
- half_field_deg: 62.23 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 10.01 to 17.46 mm at
f/4.12, with a half field of 62.23 to 51.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 10.01 | 4.12 | 62.23 | 18.93 | 3.46 | 1.95 |
| 2 | 13.27 | 4.12 | 56.44 | 8.96 | 3.42 | 6.06 |
| 3 | 17.46 | 4.12 | 51.1 | 1.51 | 2.08 | 11.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.275 | 2.9 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 32.41 | 6.15 | air | asphere |
| 3 | 31.175 | 1.4 | 1.883 / 40.8 | element 2 |
| 4 | 16.115 | 9.51 | air |  |
| 5 | -290.66 | 1.3 | 1.72916 / 54.7 | element 3 |
| 6 | 22.553 | 3.91 | air |  |
| 7 | -169.571 | 1.3 | 1.497 / 81.5 | element 4 |
| 8 | 21.068 | 0.2 | air |  |
| 9 | 21.618 | 6.82 | 1.71491 / 36.9 | element 5 |
| 10 | -85.58 | d10 | air |  |
| 11 | infinity | 1.19 | air | stop |
| 12 | 17.641 | 1 | 1.98612 / 16.5 | element 6 |
| 13 | 13.039 | 5.84 | 1.54531 / 64 | element 7 |
| 14 | -14.123 | 1 | 1.90043 / 37.4 | element 8 |
| 15 | 21.053 | 4.1 | 1.8081 / 22.8 | element 9 |
| 16 | -23.652 | d16 | air |  |
| 17 | 16.079 | 1.2 | 2.0509 / 26.9 | element 10 |
| 18 | 11.931 | 11.74 | 1.497 / 81.5 | element 11 |
| 19 | -84.81 | 0.15 | air |  |
| 20 | 30.614 | 1.2 | 1.95375 / 32.3 | element 12 |
| 21 | 11.826 | 7.43 | 1.43875 / 94.7 | element 13 |
| 22 | -101.861 | d22 | air |  |
| 23 | -37.104 | 1.5 | 1.883 / 40.8 | element 14, asphere |
| 24 | -79.002 | 15.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.97191E-05 | 2.99251E-08 | -1.74633E-10 | 3.51937E-13 | -3.26372E-16 | 1.26655E-19 |
| 2 | -2.4797 | 2.99962E-05 | -9.92794E-09 | 8.4256E-10 | -4.80444E-12 | 1.10882E-14 | -8.16079E-18 |
| 23 | 0 | -3.86203E-05 | -2.01864E-07 | 1.20212E-09 | -1.3195E-11 | 4.25469E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.01 | mm | 0.04 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.91 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.23 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.27 | mm | 0.0531 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.91 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 56.44 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.91 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.8098), `ih_3` (calculated 24.1279): the printed height
  is that without distortion.
