# Zoom lens, 8 elements, 4.673 to 25.833 mm, f/2.95 to 7.24

- lens: US8004772B2/table-23
- source: US8004772B2
- example: Table 23, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.673 to 25.833
- f_number: 2.95 to 7.24
- half_field_deg: 42.61 to 8.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.673 to 25.833 mm at f/2.95 to 7.24,
with a half field of 42.61 to 8.39 degrees. The table gives 3 positions.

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
| 1 | 4.6725 | 2.9473 | 42.6119 | 13.7226 | 2.3123 | 4.008 | 0.405568 |
| 2 | 10.3808 | 4.77127 | 20.1748 | 4.3 | 9.1093 | 3.7965 | 0.365651 |
| 3 | 25.8329 | 7.24009 | 8.3929 | 0.2 | 26.0977 | 0.7195 | 0.385516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.491 | 1.06 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 5.384 | 1.732 | air | asphere |
| 3 | 9.163 | 1.98 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 17.36 | d4 | air |  |
| 5 | 4.981 | 1.55 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 117.925 | 0.15 | air |  |
| 7 | 13.417 | 1.05 | 1.72916 / 54.7 | element 4 |
| 8 | -22.364 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -22.364 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 3.748 | 0.583 | air |  |
| 11 | 17.499 | 1.03 | 1.6968 / 55.5 | element 7 |
| 12 | -27.915 | 0.4 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -116.084 | 1.407 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -12.307 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.58085E-06 | 1.28804E-06 | -2.45481E-08 | -7.28916E-12 | 0 | 0 |
| 2 | -1.52889 | 9.08403E-04 | 1.00563E-05 | -3.70044E-06 | 2.8859E-07 | -9.37676E-09 | 1.08272E-10 |
| 3 | 0 | 1.17643E-04 | 7.85565E-06 | -2.35722E-06 | 1.72387E-07 | -5.38158E-09 | 6.18075E-11 |
| 5 | 0 | -6.97064E-04 | 1.09037E-06 | -9.75291E-06 | 2.43347E-06 | -3.2081E-07 | 1.65049E-08 |
| 14 | 0 | 3.07888E-04 | -5.28977E-05 | 1.68576E-06 | 1.34836E-09 | 1.29575E-10 | 0 |
| 15 | 0 | 5.47465E-04 | -5.13331E-05 | 1.0729E-06 | 4.69963E-08 | -1.02369E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6725 | mm | 0.0187 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40551 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.6119 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 10.3808 | mm | 0.0415 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36552 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 25.8329 | mm | 0.103 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38499 | mm | 0.0129 | printed | TABLE-US-00023 or the text next to it |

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
