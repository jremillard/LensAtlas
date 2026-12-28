# Zoom lens, 8 elements, 4.576 to 21.74 mm, f/2.91 to 6.13

- lens: US8004772B2/table-81
- source: US8004772B2
- example: Table 81, TABLE-US-00081 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.576 to 21.74
- f_number: 2.91 to 6.13
- half_field_deg: 43.66 to 9.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.576 to 21.74 mm at f/2.91 to 6.13,
with a half field of 43.66 to 9.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5762 | 2.90973 | 43.6578 | 13.7226 | 2.4223 | 3.7921 | 0.408884 |
| 2 | 10.2956 | 4.76492 | 20.3579 | 4.3 | 9.4455 | 3.2538 | 0.360257 |
| 3 | 21.7403 | 6.12812 | 9.827 | 0.2 | 21.9297 | 2.5954 | 0.366695 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.23 | 1.06 | 1.89816 / 34.5 | element 1, asphere |
| 2 | 5.453 | 1.732 | air | asphere |
| 3 | 9.427 | 1.98 | 2.13854 / 17.8 | element 2, asphere |
| 4 | 17.36 | d4 | air |  |
| 5 | 4.991 | 1.55 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 117.925 | 0.15 | air |  |
| 7 | 12.942 | 1.05 | 1.72916 / 54.7 | element 4 |
| 8 | -13.728 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -13.728 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 3.748 | 0.583 | air |  |
| 11 | 20.433 | 1.03 | 1.6968 / 55.5 | element 7 |
| 12 | -21.489 | 0.4 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -116.084 | 1.407 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -12.269 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.16032E-06 | 1.36006E-06 | -2.35032E-08 | 9.64467E-12 | 0 | 0 |
| 2 | -1.54603 | 8.6631E-04 | 1.05013E-05 | -3.56556E-06 | 2.87567E-07 | -9.59572E-09 | 1.13274E-10 |
| 3 | 0 | 5.82564E-05 | 1.23467E-05 | -2.44842E-06 | 1.70937E-07 | -5.28376E-09 | 6.04276E-11 |
| 5 | 0 | -6.59982E-04 | -1.07316E-05 | -7.67478E-06 | 2.20031E-06 | -3.14693E-07 | 1.7116E-08 |
| 14 | 0 | 3.98783E-04 | -4.87903E-05 | 2.32347E-06 | 4.49831E-08 | -3.64603E-09 | 0 |
| 15 | 0 | 6.66651E-04 | -6.35825E-05 | 3.80613E-06 | -2.17291E-08 | -2.43698E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5762 | mm | 0.0183 | printed | TABLE-US-00081 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40883 | mm | 0.006 | printed | TABLE-US-00081 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.6578 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00081 or the text next to it |
| f_2 | focal length | position 2 | 10.2956 | mm | 0.0412 | printed | TABLE-US-00081 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36012 | mm | 0.006 | printed | TABLE-US-00081 or the text next to it |
| f_3 | focal length | position 3 | 21.7403 | mm | 0.087 | printed | TABLE-US-00081 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36629 | mm | 0.0109 | printed | TABLE-US-00081 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (no ray gets through): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
