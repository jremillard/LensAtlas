# Zoom lens, 15 elements, 18.6 to 130.5 mm, f/3.48 to 5.88

- lens: US8760771B2/example-1
- source: US8760771B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 130.5
- f_number: 3.48 to 5.88
- half_field_deg: 36.29 to 5.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 15 elements and one aspheric surface. The focal length is 18.6 to 130.5 mm at
f/3.48 to 5.88, with a half field of 36.29 to 5.98 degrees. The table gives 3 positions.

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
| 1 | 18.6 | 3.48 | 36.29 | 0.9 | 26.18 | 2.83 | 7.09 | 4.8 | 35.611066 |
| 2 | 51 | 4.84 | 14.99 | 21.92 | 6.7 | 4.19 | 5.73 | 2.15 | 56.386092 |
| 3 | 130.5 | 5.88 | 5.98 | 42.41 | 1.5 | 8.87 | 1.05 | 1.5 | 71.524645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 111.698 | 2 | 1.84666 / 23.9 | element 1 |
| 3 | 55.37 | 7.65 | 1.497 / 81.5 | element 2 |
| 4 | 3384.032 | 0.15 | air |  |
| 5 | 53.774 | 6.23 | 1.66672 / 48.3 | element 3 |
| 6 | 295.614 | d6 | air |  |
| 7 | 152.605 | 1.45 | 1.91082 / 35.3 | element 4 |
| 8 | 15.649 | 7.3 | air |  |
| 9 | -48.289 | 1.2 | 1.7725 / 49.6 | element 5 |
| 10 | 64.582 | 0.29 | air |  |
| 11 | 31.507 | 6.72 | 1.84666 / 23.8 | element 6 |
| 12 | -34.468 | 1.1 | 1.7725 / 49.6 | element 7 |
| 13 | 145.612 | d13 | air |  |
| 14 | 87.716 | 1.95 | 1.78472 / 25.7 | element 8 |
| 15 | -58.571 | d15 | air |  |
| 16 | -34.608 | 0.7 | 1.90366 / 31.3 | element 9 |
| 17 | 579.002 | d17 | air |  |
| 18 | 22.161 | 4 | 1.60311 / 60.6 | element 10 |
| 19 | -55.101 | 1.61 | air |  |
| 20 | infinity | 3.3 | air | stop |
| 21 | 30.44 | 4.91 | 1.60311 / 60.6 | element 11 |
| 22 | -17.452 | 0.75 | 1.84666 / 23.8 | element 12 |
| 23 | -494.346 | 3.07 | air |  |
| 24 | -24.672 | 0.7 | 1.8 / 29.8 | element 13 |
| 25 | 13.389 | 2.54 | 1.84666 / 23.8 | element 14 |
| 26 | 53.386 | d26 | air |  |
| 27 | 94.305 | 3.99 | 1.68893 / 31.1 | element 15, asphere |
| 28 | -27.4 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 27 | 0 | -2.62044E-05 | 2.02686E-09 | -4.13481E-11 | -7.33645E-12 | 7.19025E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.6 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.29 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 51 | mm | 0.204 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.4 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.99 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 130.5 | mm | 0.522 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.56 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.98 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9709), `ih_2` (calculated 13.9832), `ih_3` (calculated
  14.0165): the printed height is that without distortion.
