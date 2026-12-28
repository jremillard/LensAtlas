# Zoom lens, 15 elements, 18.62 to 130.47 mm, f/3.46 to 5.88

- lens: US8760771B2/example-6
- source: US8760771B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.62 to 130.47
- f_number: 3.46 to 5.88
- half_field_deg: 36.27 to 5.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 15 elements and one aspheric surface. The focal length is 18.62 to 130.47 mm at
f/3.46 to 5.88, with a half field of 36.27 to 5.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.62 | 3.46 | 36.27 | 0.9 | 24.23 | 2.88 | 9.67 | 4.18 | 35.646324 |
| 2 | 51.01 | 4.8 | 14.99 | 20.86 | 1.5 | 4.92 | 10.35 | 1.83 | 56.377888 |
| 3 | 130.47 | 5.88 | 5.98 | 40.26 | 1.5 | 10.03 | 1.05 | 1.5 | 72.627954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 111.688 | 2 | 1.84666 / 23.8 | element 1 |
| 3 | 54.774 | 7.45 | 1.497 / 81.5 | element 2 |
| 4 | 12582.119 | 0.15 | air |  |
| 5 | 50.826 | 6.2 | 1.66672 / 48.3 | element 3 |
| 6 | 252.499 | d6 | air |  |
| 7 | 147.037 | 1.45 | 1.91082 / 35.3 | element 4 |
| 8 | 15.764 | 7.3 | air |  |
| 9 | -49.119 | 1.2 | 1.7725 / 49.6 | element 5 |
| 10 | 55.922 | 0.2 | air |  |
| 11 | 31.138 | 6.76 | 1.84666 / 23.8 | element 6 |
| 12 | -34.147 | 1.1 | 1.7725 / 49.6 | element 7 |
| 13 | 158.89 | d13 | air |  |
| 14 | 99.573 | 1.94 | 1.78472 / 25.7 | element 8 |
| 15 | -60.62 | d15 | air |  |
| 16 | -35.79 | 0.7 | 1.90366 / 31.3 | element 9 |
| 17 | -1633.629 | d17 | air |  |
| 18 | 23.157 | 3.96 | 1.60311 / 60.6 | element 10 |
| 19 | -59.55 | 1.3 | air |  |
| 20 | infinity | 3.42 | air | stop |
| 21 | 27.323 | 4.96 | 1.60311 / 60.6 | element 11 |
| 22 | -19.541 | 0.75 | 1.84666 / 23.8 | element 12 |
| 23 | 137.525 | 3.12 | air |  |
| 24 | -32.099 | 0.7 | 1.8 / 29.8 | element 13 |
| 25 | 11.916 | 2.77 | 1.84666 / 23.8 | element 14 |
| 26 | 46.42 | d26 | air |  |
| 27 | 68.211 | 3.84 | 1.68893 / 31.1 | element 15, asphere |
| 28 | -31.654 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 27 | 0 | -2.82069E-05 | -2.08522E-08 | 3.41633E-10 | -1.37913E-11 | 1.14524E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.62 | mm | 0.0745 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.65 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.27 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 51.01 | mm | 0.204 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.36 | mm | 0.225 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.99 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 130.47 | mm | 0.522 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.6 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.98 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 12.971), `ih_3` (calculated 14.0077): the printed height is
  that without distortion.
