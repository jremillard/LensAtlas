# Zoom lens, 9 elements, 18.54 to 53.94 mm, f/3.6 to 5.88

- lens: US8854504B2/example-1
- source: US8854504B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 53.94
- f_number: 3.6 to 5.88
- half_field_deg: 36.39 to 14.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 18.54 to 53.94 mm at f/3.6
to 5.88, with a half field of 36.39 to 14.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.6 | 36.39 | 22.95 | 9.24 | 3.27 | 13.45 | 19.62 |
| 2 | 31.42 | 4.16 | 23.5 | 8.02 | 8.4 | 9.94 | 6.79 | 29.86 |
| 3 | 53.94 | 5.88 | 14.21 | 1.4 | 4.24 | 14.44 | 2.28 | 48.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.404 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 15.798 | 5.57 | air |  |
| 3 | -69.171 | 1.1 | 1.7725 / 49.6 | element 2 |
| 4 | 47.063 | 0.33 | air |  |
| 5 | 27.077 | 2.8 | 1.92286 / 20.9 | element 3 |
| 6 | 63.057 | d6 | air |  |
| 7 | 37.271 | 2.6 | 1.58313 / 59.4 | element 4, asphere |
| 8 | -109.442 | d8 | air |  |
| 9 | 24.139 | 0.8 | 1.84666 / 23.8 | element 5 |
| 10 | 14.164 | 3.4 | 1.64 / 60.1 | element 6 |
| 11 | -63.859 | 2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 132.978 | 1.8 | 1.55332 / 71.7 | element 7 |
| 14 | 23.572 | d14 | air | asphere |
| 15 | -64.653 | 1.2 | 1.58306 / 30.2 | element 8 |
| 16 | -73.213 | 0.3 | air | asphere |
| 17 | 24.508 | 2.2 | 1.58313 / 59.4 | element 9 |
| 18 | 47.729 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.3254E-05 | -6.53558E-10 | -5.17941E-11 | 0 |
| 14 | 0 | -7.07988E-07 | -2.40702E-07 | 4.17993E-09 | 0 |
| 16 | 0 | 3.24846E-05 | 2.27137E-07 | -2.19196E-09 | 1.49756E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.62 | mm | 0.0785 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.39 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 31.42 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.86 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.5 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.94 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.89 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.21 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.4286): the printed height is that without distortion.
