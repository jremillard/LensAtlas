# Zoom lens, 10 elements, 14.49 to 40.531 mm, f/3.64 to 5.82

- lens: US8786958B2/embodiment-4
- source: US8786958B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.82
- half_field_deg: 41.03 to 14.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 10 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.82, with a half field of 41.03 to 14.88 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.6401 | 41.0303 | 16.7159 | 2.024 | 5.4788 | 14.199236 |
| 2 | 24.2343 | 5.61665 | 24.5236 | 6.6005 | 6.3838 | 6.4162 | 14.198426 |
| 3 | 40.5307 | 5.82481 | 14.8845 | 0.6 | 13.2286 | 8.2486 | 14.197149 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3126 | 0.65 | 1.91082 / 35.2 | element 1 |
| 2 | 8.5261 | 4.8079 | air |  |
| 3 | -16.4804 | 0.3 | 1.5825 / 59.4 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 28.3832 | 1.2995 | 1.94595 / 18 | element 3 |
| 6 | 103.4754 | d6 | air |  |
| 7 | 11.9927 | 2.1666 | 1.772 / 50 | element 4, asphere |
| 8 | -106.1089 | 1 | air | asphere |
| 9 | infinity | 2.1884 | air | stop |
| 10 | 47.7874 | 0.6686 | 1.8061 / 33.3 | element 5 |
| 11 | 7.0367 | 2.8204 | 1.497 / 81.6 | element 6 |
| 12 | -22.9528 | 1.2 | air |  |
| 13 | 29.1552 | 1.2273 | 1.53172 / 48.8 | element 7 |
| 14 | -978.4133 | d14 | air |  |
| 15 | 1297.8202 | 0.1 | 1.854 / 40.4 | element 8, asphere |
| 16 | 12.3826 | d16 | air | asphere |
| 17 | -47.7489 | 1.5313 | 1.54 / 56 | element 9, asphere |
| 18 | -32.605 | 0.2 | air | asphere |
| 19 | 29.9999 | 2.7911 | 1.7495 / 35 | element 10 |
| 20 | -1000 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0356E-04 | -1.39133E-06 | -2.73856E-07 | 1.1276E-08 | -1.90687E-10 | 1.28187E-12 |
| 4 | 0 | 3.22844E-05 | -9.15327E-07 | -2.93196E-07 | 1.12677E-08 | -1.69835E-10 | 9.65596E-13 |
| 7 | 0 | -5.82691E-05 | 1.70467E-06 | -7.80465E-08 | 6.18181E-10 | 0 | 0 |
| 8 | 0 | 4.26627E-05 | 1.17407E-06 | -6.81667E-08 | 5.47668E-10 | 0 | 0 |
| 15 | 0 | 1E-04 | -8.01334E-06 | 1.49083E-07 | 2.08059E-11 | 0 | 0 |
| 16 | 0 | 1.30958E-04 | -7.85025E-06 | 7.7232E-08 | 1.16418E-09 | 0 | 0 |
| 17 | 0 | 1.10594E-04 | -5.89232E-07 | -5.31506E-09 | 5.30193E-10 | -1.6055E-11 | 1.12977E-13 |
| 18 | 0 | 4.43715E-05 | 8.72087E-07 | -6.01224E-08 | 1.54512E-09 | -2.22912E-11 | 1.10694E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0303 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24.2343 | mm | 0.0969 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.5236 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 40.5307 | mm | 0.162 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.8845 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
