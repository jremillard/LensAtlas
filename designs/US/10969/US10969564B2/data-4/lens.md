# Zoom lens, 12 elements, 9.06 to 42.7 mm, f/1.85 to 2.88

- lens: US10969564B2/data-4
- source: US10969564B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.7
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
12 elements and 5 aspheric surfaces. The focal length is 9.06 to 42.7 mm at f/1.85 to 2.88, with a
half field of 35.52 to 10.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.38 | 13.14 | 6.73 | 7.85 | 3.59 | 2.57 | 4.09 |
| 2 | 20 | 2.54 | 20.74 | 7.02 | 1.73 | 4.83 | 5.77 | 7.63 | 3.69 | 8.43 |
| 3 | 42.7 | 2.88 | 10.47 | 18.7 | 0.97 | 0.15 | 1 | 14.14 | 9.22 | 3.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.98 | 0.85 | 1.94595 / 18 | element 1 |
| 2 | 23.269 | 3.95 | 1.76385 / 48.5 | element 2 |
| 3 | 212.933 | d3 | air |  |
| 4 | 116.967 | 0.56 | 1.7725 / 49.6 | element 3 |
| 5 | 11.1 | 4.47 | air |  |
| 6 | -22.449 | 0.4 | 1.55332 / 71.7 | element 4, asphere |
| 7 | 21.206 | 0.06 | air |  |
| 8 | 19.038 | 1.24 | 1.94595 / 18 | element 5 |
| 9 | 40.549 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.86 | 2.44 | 1.8208 / 42.7 | element 6, asphere |
| 12 | -86.678 | 0.1 | air | asphere |
| 13 | 12.48 | 2.39 | 1.59522 / 67.7 | element 7 |
| 14 | 99.885 | 0.45 | 1.85478 / 24.8 | element 8 |
| 15 | 10.318 | 2.33 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 20.775 | 2.19 | 1.713 / 53.9 | element 9 |
| 18 | -439.854 | d18 | air |  |
| 19 | 50.598 | 1.83 | 1.4971 / 81.6 | element 10, asphere |
| 20 | -42.568 | d20 | air |  |
| 21 | -18.473 | 0.55 | 1.8081 / 22.8 | element 11 |
| 22 | -244.725 | 0.1 | air |  |
| 23 | 22.243 | 1.78 | 1.85135 / 40.1 | element 12, asphere |
| 24 | 85.135 | d24 | air |  |
| 25 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.91937E-06 | -1.3682E-07 | 7.77174E-10 | -4.3882E-12 |
| 11 | 0 | -2.50305E-05 | -2.36043E-08 | 0 | 0 |
| 12 | 0 | 1.65996E-05 | 1.94702E-08 | -2.62546E-10 | 0 |
| 19 | 0 | -1.93284E-05 | -1.62168E-07 | -5.78277E-11 | 7.96367E-13 |
| 23 | 0 | -3.65896E-05 | -2.29863E-08 | 3.86575E-09 | -3.92077E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.88 | mm | 0.0235 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.22 | mm | 0.0409 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.74 deg, position 2 | 7.57 | mm | 0.151 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 42.7 | mm | 0.171 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.47 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.65916), `ih_2` (calculated 7.38058), `ih_3` (calculated
  8.4855): the printed height is that without distortion.
