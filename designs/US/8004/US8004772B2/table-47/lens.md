# Zoom lens, 7 elements, 4.823 to 23.869 mm, f/2.93 to 6.02

- lens: US8004772B2/table-47
- source: US8004772B2
- example: Table 47, TABLE-US-00047 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.823 to 23.869
- f_number: 2.93 to 6.02
- half_field_deg: 41.29 to 8.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.823 to 23.869 mm at f/2.93 to 6.02,
with a half field of 41.29 to 8.83 degrees. The table gives 3 positions.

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
| 1 | 4.823 | 2.92673 | 41.2896 | 15.5588 | 2.636 | 3.2715 | 0.429663 |
| 2 | 9.8989 | 4.29935 | 20.6747 | 5.1363 | 6.7258 | 3.9858 | 0.358665 |
| 3 | 23.8686 | 6.02423 | 8.8279 | 0.2 | 20.8516 | 2.6861 | 0.388056 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.99756 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 5.92693 | 1.504 | air | asphere |
| 3 | 8.66891 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 6.04238 | 1.473 | 1.68863 / 52.8 | element 3, asphere |
| 6 | -31.84957 | 0.1 | air |  |
| 7 | 7.97831 | 1.5226 | 1.83481 / 42.7 | element 4 |
| 8 | -7.42943 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -7.42943 | 0.4 | 1.71736 / 29.5 | element 6 |
| 10 | 3.50287 | 0.985 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -124.5368 | 1.334 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -11.63546 | d13 | air | asphere |
| 14 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.40989 | 8.22545E-04 | 7.45234E-06 | -3.31504E-06 | 2.82561E-07 | -9.82067E-09 | 1.18701E-10 |
| 3 | 0 | 1.68883E-04 | 3.36E-06 | -2.18923E-06 | 1.71073E-07 | -5.50897E-09 | 6.19721E-11 |
| 5 | 0 | -9.17209E-04 | -1.14922E-05 | -3.86295E-07 | -1.69119E-07 | 3.29873E-08 | -1.52387E-09 |
| 12 | 0 | 3.44434E-05 | 2.52919E-05 | -1.15251E-06 | 1.31557E-07 | -3.96388E-09 | 0 |
| 13 | 0 | 5.44445E-04 | -1.16407E-05 | 1.60284E-06 | 3.3308E-08 | -2.54996E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.823 | mm | 0.0193 | printed | TABLE-US-00047 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.42965 | mm | 0.006 | printed | TABLE-US-00047 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2896 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00047 or the text next to it |
| f_2 | focal length | position 2 | 9.8989 | mm | 0.0396 | printed | TABLE-US-00047 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.35867 | mm | 0.006 | printed | TABLE-US-00047 or the text next to it |
| f_3 | focal length | position 3 | 23.8686 | mm | 0.0955 | printed | TABLE-US-00047 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38805 | mm | 0.0119 | printed | TABLE-US-00047 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 3.67158): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
