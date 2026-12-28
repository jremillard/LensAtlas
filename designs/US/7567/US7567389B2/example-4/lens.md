# Zoom lens, 11 elements, 3.753 to 18.012 mm, f/3.5 to 6

- lens: US7567389B2/example-4
- source: US7567389B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.753 to 18.012
- f_number: 3.5 to 6
- half_field_deg: 38.58 to 8.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 11 elements and 6 aspheric surfaces. The focal length is 3.753 to 18.012
mm at f/3.5 to 6, with a half field of 38.58 to 8.79 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.753 | 3.5 | 38.58 | 7.0943 | 0.4044 | 7.6943 | 3.3649 | 1.4422 | 0.498838 |
| 2 | 8.256 | 4.675 | 18.475 | 4.0795 | 3.4191 | 4.6795 | 1.2746 | 6.5472 | 0.49841 |
| 3 | 18.012 | 6 | 8.789 | 0.4 | 7.0986 | 1 | 0.9798 | 10.5215 | 0.498136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.198 | 0.7 | 1.8047 / 40.95 | element 1 |
| 2 | 5.968 | 2.6 | air | asphere |
| 3 | infinity | 8 | 1.90366 / 31.31 |  |
| 4 | infinity | d4 | air |  |
| 5 | 9.714 | 2.3 | 1.6935 / 53.39 | element 2, asphere |
| 6 | -9.48 | 0.4 | 1.84666 / 23.78 | element 3 |
| 7 | -14.79 | d7 | air |  |
| 8 | -14.509 | 0.4 | 1.7725 / 49.65 | element 4 |
| 9 | 4.69 | 1.15 | 1.92286 / 20.88 | element 5 |
| 10 | 8.924 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 10.423 | 1.55 | 1.717 / 47.99 | element 6 |
| 13 | -5.256 | 0.4 | 1.84666 / 23.78 | element 7 |
| 14 | -12.097 | 0.1 | air |  |
| 15 | 5.7 | 1.15 | 1.84666 / 23.78 | element 8 |
| 16 | 2.641 | 1.75 | 1.62004 / 36.3 | element 9 |
| 17 | 8.105 | d17 | air |  |
| 18 | 45.094 | 0.7 | 1.53048 / 55.72 | element 10, asphere |
| 19 | 4.948 | d19 | air | asphere |
| 20 | -61.06 | 1.8 | 1.607 / 27.1 | element 11, asphere |
| 21 | -5.056 | 0.5 | air | asphere |
| 22 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.2363E-04 | -5.6879E-06 | 9.9244E-08 | -1.1579E-08 |
| 5 | 0 | -2.3895E-04 | -3.3035E-06 | 2.2939E-07 | -7.7843E-09 |
| 18 | 0 | -1.1284E-05 | -8.0172E-04 | 4.4194E-04 | -4.5649E-05 |
| 19 | 0 | 9.383E-04 | -1.2695E-03 | 5.8122E-04 | -6.1016E-05 |
| 20 | 0 | -2.2838E-03 | 8.792E-04 | -6.029E-05 | 9.8138E-07 |
| 21 | 0 | -1.0449E-04 | 1.2492E-03 | -9.8593E-05 | 1.9595E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.753 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.58 deg, position 1 | 2.848 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.256 | mm | 0.033 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4999 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.475 deg, position 2 | 2.848 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.012 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4998 | mm | 0.00901 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.789 deg, position 3 | 2.848 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
