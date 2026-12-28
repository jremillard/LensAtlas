# Zoom lens, 9 elements, 18.5 to 50 mm, f/3.6 to 5.8

- lens: US8958007B2/example-6
- source: US8958007B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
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
the same". It has 9 elements and one aspheric surface. The focal length is 18.5 to 50 mm at f/3.6 to
5.8, with a half field of 36.44 to 15.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d19 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 38.6 | 35.41 |
| 2 | 31.1 | 4.46 | 23.71 | 14.11 | 47.57 |
| 3 | 50 | 5.8 | 15.28 | 0.52 | 65.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.673 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 18.946 | 5.07 | air | asphere |
| 3 | 55.594 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 19.022 | 5.6 | air |  |
| 5 | 23.964 | 3.2 | 1.78472 / 25.7 | element 3 |
| 6 | 47.434 | d6 | air |  |
| 7 | 40.959 | 2 | 1.51633 / 64.1 | element 4 |
| 8 | -201.861 | 4.45 | air |  |
| 9 | -28.676 | 0.9 | 1.7725 / 49.6 | element 5 |
| 10 | -85.337 | 1.54 | air |  |
| 11 | 32.423 | 3 | 1.6779 / 55.3 | element 6 |
| 12 | -46.634 | 1.04 | air |  |
| 13 | infinity | 0.98 | air | stop |
| 14 | 21.471 | 2.5 | 1.60311 / 60.6 | element 7 |
| 15 | 977.344 | 0.91 | air |  |
| 16 | -44.615 | 3.66 | 1.738 / 32.3 | element 8 |
| 17 | 16.43 | 2.56 | air |  |
| 18 | 70.329 | 2.5 | 1.51742 / 52.4 | element 9 |
| 19 | -24.874 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.13651E-06 | -4.27025E-08 | 1.32976E-10 | -6.45914E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.41 | mm | 0.142 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 31.1 | mm | 0.124 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.57 | mm | 0.19 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.71 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.82 | mm | 0.263 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.28 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.9082): the printed height is that without distortion.
