# Zoom lens, 7 elements, 4.944 to 24.589 mm, f/2.87 to 6.03

- lens: US8004772B2/table-44
- source: US8004772B2
- example: Table 44, TABLE-US-00044 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.944 to 24.589
- f_number: 2.87 to 6.03
- half_field_deg: 40.6 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.944 to 24.589 mm at f/2.87 to 6.03,
with a half field of 40.6 to 8.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.944 | 2.86849 | 40.5984 | 15.4234 | 2.636 | 3.3894 | 0.429109 |
| 2 | 10.9999 | 4.47181 | 18.7047 | 4.4723 | 7.7519 | 4.023 | 0.352292 |
| 3 | 24.5887 | 6.02934 | 8.5997 | 0.2 | 21.3068 | 2.6861 | 0.387003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.11508 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 5.93643 | 1.504 | air | asphere |
| 3 | 8.67244 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 6.04644 | 1.5007 | 1.68863 / 52.8 | element 3, asphere |
| 6 | -31.45638 | 0.1 | air |  |
| 7 | 8.02778 | 1.526 | 1.83481 / 42.7 | element 4 |
| 8 | -7.47219 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -7.47219 | 0.4 | 1.71736 / 29.5 | element 6 |
| 10 | 3.50287 | 0.985 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -107.3142 | 1.334 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -12.02005 | d13 | air | asphere |
| 14 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.40725 | 8.24033E-04 | 7.65767E-06 | -3.31358E-06 | 2.82628E-07 | -9.81656E-09 | 1.18891E-10 |
| 3 | 0 | 1.68357E-04 | 3.35244E-06 | -2.18545E-06 | 1.71187E-07 | -5.50659E-09 | 6.20096E-11 |
| 5 | 0 | -9.09029E-04 | -1.11663E-05 | -3.76602E-07 | -1.69774E-07 | 3.26901E-08 | -1.59319E-09 |
| 12 | 0 | 4.98372E-05 | 2.36765E-05 | -1.16504E-06 | 1.33583E-07 | -4.0736E-09 | 0 |
| 13 | 0 | 5.23496E-04 | -1.1894E-05 | 1.57366E-06 | 3.0591E-08 | -2.5168E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.944 | mm | 0.0198 | printed | TABLE-US-00044 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4291 | mm | 0.006 | printed | TABLE-US-00044 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5984 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00044 or the text next to it |
| f_2 | focal length | position 2 | 10.9999 | mm | 0.044 | printed | TABLE-US-00044 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.35221 | mm | 0.006 | printed | TABLE-US-00044 or the text next to it |
| f_3 | focal length | position 3 | 24.5887 | mm | 0.0984 | printed | TABLE-US-00044 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38698 | mm | 0.0123 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 3.70945): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
