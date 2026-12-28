# Zoom lens, 9 elements, 18.2 to 52.1 mm, f/3.61 to 7

- lens: US9097880B2/example-5
- source: US9097880B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 52.1
- f_number: 3.61 to 7
- half_field_deg: 36.77 to 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 18.2 to 52.1 mm at f/3.61
to 7, with a half field of 36.77 to 14.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.61 | 36.77 | 23.01 | 2.25 | 10.36 | 7.83 | 0.504243 |
| 2 | 35.22 | 5.31 | 21.11 | 7.71 | 0.85 | 9.43 | 19.32 | 0.488713 |
| 3 | 52.1 | 7 | 14.63 | 3.28 | -0.56 | 8.98 | 30.33 | 0.481273 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.292 | 0.7 | 1.883 / 40.8 | element 1 |
| 2 | 15.755 | 0.27 | air |  |
| 3 | 15.9 | 1.74 | 1.5311 / 56 | element 2 |
| 4 | 15.473 | 2.93 | air | asphere |
| 5 | 17.356 | 2.6 | 1.92286 / 20.9 | element 3 |
| 6 | 26.517 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 10.078 | 3 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 41.379 | 0.49 | air |  |
| 10 | 19.773 | 2.6 | 1.55332 / 71.7 | element 5 |
| 11 | -20.609 | 0.7 | 1.76182 / 26.5 | element 6 |
| 12 | 31.011 | 0.64 | air |  |
| 13 | -96.706 | 0.9 | 1.76802 / 49.2 | element 7 |
| 14 | 1103.906 | d14 | air | asphere |
| 15 | 901.149 | 2.1 | 1.80518 / 25.4 | element 8 |
| 16 | -36.521 | 2.36 | air |  |
| 17 | -14.4 | 0.9 | 1.804 / 46.6 | element 9 |
| 18 | -38.55 | d18 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.50689E-06 | 4.97218E-08 | -4.36623E-10 | 1.27517E-12 |
| 8 | 0 | 3.85936E-05 | 2.90621E-07 | 1.75936E-08 | 0 |
| 14 | 0 | 3.14991E-04 | 2.32339E-06 | 1.57121E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.77 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 35.22 | mm | 0.141 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.11 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 52.1 | mm | 0.208 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.63 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 11.8172): the printed height is that without distortion.
