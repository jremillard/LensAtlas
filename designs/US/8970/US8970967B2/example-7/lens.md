# Zoom lens, 6 elements, 22.1 to 46.19 mm, f/3.6 to 5.6

- lens: US8970967B2/example-7
- source: US8970967B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.1 to 46.19
- f_number: 3.6 to 5.6
- half_field_deg: 31.72 to 16.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image-pickup apparatus having the
same, and image projection apparatus having the same". It has 6 elements and 2 aspheric surfaces.
The focal length is 22.1 to 46.19 mm at f/3.6 to 5.6, with a half field of 31.72 to 16.48 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 |
|---|---|---|---|---|---|
| 1 | 22.1 | 3.6 | 31.72 | 18.95 | 28.16 |
| 2 | 34.22 | 4.59 | 21.76 | 6.74 | 36.68 |
| 3 | 46.19 | 5.6 | 16.48 | 0.97 | 45.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.239 | 1.05 | 1.6968 / 55.5 | element 1 |
| 2 | 13.032 | 0.1 | 1.67271 / 16.7 | element 2 |
| 3 | 10.686 | 3.1 | air | asphere |
| 4 | 14.676 | 2.1 | 1.80809 / 22.8 | element 3 |
| 5 | 25.276 | d5 | air |  |
| 6 | 13.575 | 2.4 | 1.6968 / 55.5 | element 4 |
| 7 | -66.124 | 1.05 | air |  |
| 8 | infinity | 1.05 | air | stop |
| 9 | -34.745 | 1.2 | 1.92286 / 18.9 | element 5 |
| 10 | -10295.023 | 4.8 | air |  |
| 11 | -49.447 | 1.8 | 1.59201 / 67 | element 6 |
| 12 | -31.525 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.43089E-05 | -3.93339E-07 | 3.2489E-09 | -6.97561E-11 |
| 12 | 0 | 1.47371E-04 | -1.81007E-06 | 1.79631E-07 | -3.43776E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.1 | mm | 0.0884 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.16 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.72 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 34.22 | mm | 0.137 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.68 | mm | 0.147 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.76 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 46.19 | mm | 0.185 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.09 | mm | 0.18 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.48 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.975): the printed height is that without distortion.
