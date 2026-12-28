# Zoom lens, 13 elements, 4.12 to 58.297 mm, f/1.48 to 3.01

- lens: US10502937B2/example-3
- source: US10502937B2
- example: Example 3, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12 to 58.297
- f_number: 1.48 to 3.01
- half_field_deg: 43.7 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
4.12 to 58.297 mm at f/1.48 to 3.01, with a half field of 43.7 to 3.5 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.12 | 1.484 | 43.7 | 0.604 | 35.519 | 9.69 | 2.297 | 6.708 | 3.500617 |
| 2 | 14.36 | 2.397 | 14 | 20.072 | 16.051 | 3.553 | 5.869 | 9.273 | 3.500633 |
| 3 | 58.297 | 3.013 | 3.5 | 34.919 | 1.204 | 1.192 | 10.08 | 7.423 | 3.501277 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.005 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 35.351 | 9.1 | 1.497 / 81.54 | element 2 |
| 3 | 556.142 | 0.15 | air |  |
| 4 | 37.613 | 5.301 | 1.83481 / 42.73 | element 3 |
| 5 | 144.781 | d5 | air |  |
| 6 | 112.563 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 9.6 | 6.939 | air |  |
| 8 | -18.115 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 19.642 | 0.973 | air | asphere |
| 10 | 29.276 | 3.05 | 2.00069 / 25.46 | element 6 |
| 11 | -40.46 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 19.371 | 3.417 | 1.8061 / 40.88 | element 7, asphere |
| 14 | -95.803 | 1.305 | air | asphere |
| 15 | 17.752 | 1.543 | 2.00069 / 25.46 | element 8 |
| 16 | 9.05 | 4.903 | 1.497 / 81.54 | element 9 |
| 17 | -31.352 | d17 | air |  |
| 18 | -26.225 | 0.9 | 1.51633 / 64.14 | element 10, asphere |
| 19 | 11.82 | d19 | air | asphere |
| 20 | 23.406 | 4.507 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -13.918 | 0.978 | air | asphere |
| 22 | 31.153 | 0.523 | 1.92286 / 20.88 | element 12 |
| 23 | 8.029 | 3.973 | 1.90043 / 37.37 | element 13 |
| 24 | 56.536 | 1.056 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.804E-04 | -5.7306E-06 | 1.2223E-07 | -1.3608E-09 | 5.585E-12 |
| 9 | 0 | 9.3568E-05 | -5.6706E-06 | 1.2598E-07 | -1.4641E-09 | 6.6486E-12 |
| 13 | 0 | -1.5444E-06 | -3.8162E-07 | 7.5409E-09 | -1.441E-10 | -7.4949E-13 |
| 14 | 0 | 3.2224E-05 | -5.6443E-07 | 9.14E-09 | -2.2515E-10 | 2.2946E-13 |
| 18 | 0 | -4.6655E-04 | 4.0797E-06 | 1.1116E-07 | -3.0034E-10 | -2.9231E-11 |
| 19 | 0 | -5.5913E-04 | -3.7692E-07 | 1.5657E-07 | 1.9342E-09 | -8.2074E-11 |
| 20 | 0 | 2.4142E-05 | -3.4236E-06 | 3.9403E-08 | -1.0748E-09 | 0 |
| 21 | 0 | 1.9598E-04 | -2.1474E-06 | -7.1613E-09 | -3.4423E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.886 | mm | 0.0195 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.7 deg, position 1 | 3.75 | mm | 0.075 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 14.36 | mm | 0.0574 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.886 | mm | 0.0195 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 58.297 | mm | 0.233 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.886 | mm | 0.0291 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
