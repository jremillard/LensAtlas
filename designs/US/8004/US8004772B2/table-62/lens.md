# Zoom lens, 7 elements, 4.268 to 20.43 mm, f/2.87 to 6.2

- lens: US8004772B2/table-62
- source: US8004772B2
- example: Table 62, TABLE-US-00062 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.268 to 20.43
- f_number: 2.87 to 6.2
- half_field_deg: 43.47 to 10.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 4.268 to 20.43 mm at f/2.87 to 6.2,
with a half field of 43.47 to 10.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2681 | 2.86927 | 43.4719 | 11.44 | 1.2161 | 4.219 | 1.028172 |
| 2 | 10.4357 | 5.02409 | 19.4769 | 2.857 | 9.823 | 3.7453 | 1.001696 |
| 3 | 20.4301 | 6.20159 | 10.0548 | 0.15 | 23.2974 | 1.6711 | 1.034727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.567 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.76 | 1.942 | air | asphere |
| 3 | 7.015 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 10.727 | d4 | air |  |
| 5 | 4.236 | 2 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 9.393 | 0.5 | 1.64769 / 33.8 | element 4 |
| 7 | 3.648 | 0.48 | air |  |
| 8 | 8.263 | 0.5 | 1.76183 / 26.5 | element 5 |
| 9 | 4.006 | 2 | 1.60311 / 60.6 | element 6 |
| 10 | -11.642 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 34.683 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -27.649 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.61641E-04 | -5.02438E-06 | 2.59231E-08 | 0 |
| 2 | -1.53173 | 1.65738E-03 | 2.09911E-05 | 1.66275E-07 | -3.6965E-09 |
| 5 | -0.439707 | -2.39404E-05 | 2.26135E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2681 | mm | 0.0171 | printed | TABLE-US-00062 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02817 | mm | 0.006 | printed | TABLE-US-00062 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.4719 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00062 or the text next to it |
| f_2 | focal length | position 2 | 10.4357 | mm | 0.0417 | printed | TABLE-US-00062 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0017 | mm | 0.006 | printed | TABLE-US-00062 or the text next to it |
| f_3 | focal length | position 3 | 20.4301 | mm | 0.0817 | printed | TABLE-US-00062 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.03473 | mm | 0.0102 | printed | TABLE-US-00062 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 3.38714): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
