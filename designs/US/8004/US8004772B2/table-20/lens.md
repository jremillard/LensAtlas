# Zoom lens, 8 elements, 4.593 to 24.602 mm, f/2.91 to 6.92

- lens: US8004772B2/table-20
- source: US8004772B2
- example: Table 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.593 to 24.602
- f_number: 2.91 to 6.92
- half_field_deg: 43.53 to 8.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.593 to 24.602 mm at f/2.91 to 6.92,
with a half field of 43.53 to 8.89 degrees. The table gives 3 positions.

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
| 1 | 4.5928 | 2.90896 | 43.5348 | 13.7226 | 2.252 | 3.9365 | 0.404823 |
| 2 | 10.295 | 4.74737 | 20.5052 | 4.3 | 9.2104 | 3.5152 | 0.361425 |
| 3 | 24.6021 | 6.91879 | 8.8865 | 0.2 | 24.8417 | 0.9346 | 0.373689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.912 | 1.06 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 5.429 | 1.732 | air | asphere |
| 3 | 9.156 | 1.98 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 17.36 | d4 | air |  |
| 5 | 4.974 | 1.55 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 117.925 | 0.15 | air |  |
| 7 | 13.339 | 1.05 | 1.72916 / 54.7 | element 4 |
| 8 | -20.65 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -20.65 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 3.748 | 0.583 | air |  |
| 11 | 17.95 | 1.03 | 1.6968 / 55.5 | element 7 |
| 12 | -25.802 | 0.4 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -116.084 | 1.407 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -12.283 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.5274E-06 | 1.34755E-06 | -2.37945E-08 | 6.53313E-12 | 0 | 0 |
| 2 | -1.51232 | 9.13792E-04 | 1.00193E-05 | -3.69775E-06 | 2.88686E-07 | -9.37576E-09 | 1.08259E-10 |
| 3 | 0 | 1.27176E-04 | 7.89593E-06 | -2.36128E-06 | 1.72237E-07 | -5.38467E-09 | 6.18081E-11 |
| 5 | 0 | -7.0696E-04 | -3.25988E-07 | -9.87767E-06 | 2.42687E-06 | -3.19796E-07 | 1.7021E-08 |
| 14 | 0 | 3.70421E-04 | -5.43849E-05 | 1.64888E-06 | 1.80901E-09 | -5.31193E-09 | 0 |
| 15 | 0 | 5.24695E-04 | -4.63237E-05 | 1.20665E-06 | 4.10694E-09 | -4.23522E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5928 | mm | 0.0184 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.40477 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.5348 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 10.295 | mm | 0.0412 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.3613 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 24.6021 | mm | 0.0984 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.3732 | mm | 0.0123 | printed | TABLE-US-00020 or the text next to it |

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
