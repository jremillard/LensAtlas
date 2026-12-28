# Zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82

- lens: US8743471B2/embodiment-4
- source: US8743471B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.82
- half_field_deg: 40.35 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.82, with a half field of 40.35 to 14.87 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.64026 | 40.351 | 21.4345 | 2.0157 | 5.7087 | 14.198007 |
| 2 | 24.234 | 5.61666 | 24.4581 | 8.2733 | 6.2285 | 6.678 | 14.197976 |
| 3 | 40.5305 | 5.8241 | 14.8742 | 0.6 | 12.6194 | 9.1882 | 14.19768 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1572 | 0.8 | 1.91082 / 35.2 | element 1 |
| 2 | 9.8328 | 5.7551 | air |  |
| 3 | -23.5919 | 0.45 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 29.7168 | 1.4436 | 1.94595 / 18 | element 3 |
| 6 | 85.1532 | d6 | air |  |
| 7 | 12.4225 | 2.0568 | 1.772 / 50 | element 4, asphere |
| 8 | -228.2432 | 1 | air | asphere |
| 9 | infinity | 2.23 | air | stop |
| 10 | 39.7153 | 1.2813 | 1.8061 / 33.3 | element 5 |
| 11 | 6.9518 | 2.5655 | 1.497 / 81.6 | element 6 |
| 12 | -30.4707 | 1.5 | air |  |
| 13 | 47.0449 | 1.2469 | 1.53172 / 48.8 | element 7 |
| 14 | -153.2864 | d14 | air |  |
| 15 | -90.5731 | 0.3 | 1.81 / 41 | element 8, asphere |
| 16 | 14.2664 | d16 | air | asphere |
| 17 | 32.7655 | 3.3825 | 1.81 / 41 | element 9, asphere |
| 18 | -83.3716 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.32553E-05 | -2.96916E-06 | 4.30005E-08 | -3.53159E-10 | 0 | 0 |
| 4 | 0 | 3.22844E-05 | -2.91391E-06 | 3.77275E-08 | -2.93792E-10 | 0 | 0 |
| 7 | 0 | -3.66178E-05 | 1.19556E-06 | -5.26568E-08 | 6.82463E-10 | 0 | 0 |
| 8 | 0 | 3.52145E-05 | 9.19306E-07 | -4.75489E-08 | 6.62628E-10 | 0 | 0 |
| 15 | 0 | 1E-04 | -7.26102E-06 | 1.52788E-07 | 4.07714E-10 | 0 | 0 |
| 16 | 0 | 1.01829E-04 | -6.25821E-06 | 8.90426E-08 | 8.25375E-10 | 0 | 0 |
| 17 | 0 | -5.80273E-05 | 1.02178E-06 | -1.20401E-08 | 1.3822E-10 | -1.4319E-12 | 4.6459E-15 |
| 18 | 0 | -6.267E-05 | 5.15668E-07 | -2.52254E-09 | 6.78134E-11 | -1.19011E-12 | 4.17696E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.351 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 40.5305 | mm | 0.162 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
