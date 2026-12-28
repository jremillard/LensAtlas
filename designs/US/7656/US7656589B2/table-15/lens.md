# Zoom lens, 11 elements, 4.77 to 44.8 mm, f/3.36 to 4.97

- lens: US7656589B2/table-15
- source: US7656589B2
- example: Table 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.77 to 44.8
- f_number: 3.36 to 4.97
- half_field_deg: 38.52 to 4.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.77 to 44.8 mm at f/3.36 to 4.97,
with a half field of 38.52 to 4.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.77 | 3.36 | 38.52 | 0.6 | 15.217 | 4.173 | 3.099 | 0.935045 |
| 2 | 14.73 | 4.6 | 13.5 | 9.958 | 5.633 | 7.54 | 6.196 | 0.947298 |
| 3 | 44.8 | 4.97 | 4.52 | 20.359 | 1.15 | 12.342 | 2.592 | 0.924657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.468 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 27.248 | 3.3 | 1.497 / 81.6 | element 2 |
| 3 | -149.983 | 0.15 | air |  |
| 4 | 21.64 | 2.3 | 1.72916 / 54.7 | element 3 |
| 5 | 48.75 | d5 | air |  |
| 6 | 121.766 | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.804 | 3.12 | air | asphere |
| 8 | -12.801 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 38.803 | 0.2 | air |  |
| 10 | 16.009 | 1.43 | 1.92286 / 20.9 | element 6 |
| 11 | -59.796 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.493 | 1.893 | 1.48749 / 70.4 | element 7 |
| 14 | 1005.496 | 1.387 | air |  |
| 15 | 9.936 | 1.519 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -45.288 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 6 | d17 | air |  |
| 18 | 11.023 | 1.4 | 1.48749 / 70.4 | element 10 |
| 19 | 59.501 | d19 | air |  |
| 20 | 19.386 | 0.9 | 1.51443 / 63.3 | element 11, asphere |
| 21 | 97.2 | 0.6 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.33E-04 | -3.05E-06 | -5.64E-08 | 1.44E-09 |
| 7 | 0 | -1.8E-04 | -1.65E-05 | 1.51E-06 | -1.49E-07 |
| 15 | 0 | -1.74E-03 | -4.93E-05 | -1.55E-05 | 8.07E-07 |
| 20 | 0 | -3.41E-04 | 4.9E-05 | -2.78E-06 | 8.57E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.77 | mm | 0.0191 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 14.73 | mm | 0.0589 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 44.8 | mm | 0.179 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
