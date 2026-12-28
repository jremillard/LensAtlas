# Zoom lens, 9 elements, 3.9 to 14.94 mm, f/2.75 to 5.78

- lens: US9429767B2/table-21
- source: US9429767B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.9 to 14.94
- f_number: 2.75 to 5.78
- half_field_deg: 37.77 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 9 elements and 6
aspheric surfaces. The focal length is 3.9 to 14.94 mm at f/2.75 to 5.78, with a half field of 37.77
to 11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.9 | 2.75 | 37.77 | 12.434 | 1.54 | 2 | 0.370774 |
| 2 | 8.6 | 4.37 | 19.17 | 5.06 | 3.156 | 7.759 | 0.37065 |
| 3 | 14.94 | 5.78 | 11.1 | 0.511 | 10.282 | 5.181 | 0.373206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.878 | 0.5 | 1.59201 / 67 | element 1, asphere |
| 2 | 5.604 | 1.583 | air | asphere |
| 3 | infinity | 5.815 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.647 | air |  |
| 5 | -10.678 | 0.5 | 1.5168 / 64.2 | element 2 |
| 6 | 13.529 | 0.1 | air |  |
| 7 | 14.225 | 1.094 | 2.001 / 29.1 | element 3 |
| 8 | 2811.388 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 4.996 | 1.717 | 1.55332 / 71.7 | element 4, asphere |
| 11 | -12.988 | 0.705 | air | asphere |
| 12 | 12.825 | 1.404 | 1.59282 / 68.6 | element 5 |
| 13 | -7.083 | 0.8 | 1.83481 / 42.7 | element 6 |
| 14 | 3.917 | 0.353 | air |  |
| 15 | 4.789 | 1.618 | 1.497 / 81.6 | element 7 |
| 16 | -11.244 | d16 | air |  |
| 17 | -16.974 | 0.55 | 1.437 / 95.1 | element 8 |
| 18 | 9.011 | d18 | air |  |
| 19 | 12.144 | 1.588 | 1.54358 / 55.7 | element 9, asphere |
| 20 | -15.657 | 0.327 | air | asphere |
| 21 | infinity | 4.935 | 1.618 / 63.4 |  |
| 22 | infinity | 0.2 | air |  |
| 23 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.04478E-06 | 1.10363E-05 | -1.70802E-07 |
| 2 | 0 | -1.3239E-04 | -8.43031E-06 | 1.45845E-06 |
| 10 | 0 | -6.55041E-04 | -4.06611E-06 | 0 |
| 11 | 0 | 5.63002E-04 | 7.62235E-06 | 0 |
| 19 | 0 | 7.17734E-04 | -9.9923E-05 | 2.11002E-06 |
| 20 | 0 | 9.26918E-04 | -1.32116E-04 | 3.30208E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.77 deg, position 1 | 2.46 | mm | 0.0492 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.17 deg, position 2 | 2.85 | mm | 0.057 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 14.94 | mm | 0.0598 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.00747 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.1 deg, position 3 | 2.9 | mm | 0.058 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
