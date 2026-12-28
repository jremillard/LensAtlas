# Zoom lens, 12 elements, 3.88 to 30.93 mm, f/1.65 to 4

- lens: US10310240B2/data-3
- source: US10310240B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.88 to 30.93
- f_number: 1.65 to 4
- half_field_deg: 61.1 to 8.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 5 aspheric surfaces. The focal length is 3.88 to 30.93
mm at f/1.65 to 4, with a half field of 61.1 to 8.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.88 | 1.65 | 61.1 | 0.6 | 38.03 | 12 | 1.67 | 3.12 |
| 2 | 14.36 | 2.59 | 17 | 26.31 | 8.01 | 4.27 | 4.01 | 12.84 |
| 3 | 30.93 | 4 | 8.03 | 17.7 | 1.8 | 1 | 6.41 | 28.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.37 | 2.25 | 1.6968 / 55.5 | element 1 |
| 2 | 74.772 | d2 | air |  |
| 3 | 38.088 | 1.3 | 1.91082 / 35.3 | element 2 |
| 4 | 11.869 | 7.81 | air |  |
| 5 | -463.501 | 0.95 | 1.83481 / 42.7 | element 3 |
| 6 | 60.932 | 3.14 | air |  |
| 7 | -26.416 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | 43.335 | 2.28 | 1.95906 / 17.5 | element 5 |
| 9 | -196.227 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 12.473 | 4.24 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -73.982 | 3.88 | air | asphere |
| 13 | 22.017 | 0.5 | 1.834 / 37.2 | element 7 |
| 14 | 11.988 | 0.9 | air |  |
| 15 | 16.501 | 0.5 | 2.00069 / 25.5 | element 8 |
| 16 | 11.19 | 4.83 | 1.4971 / 81.6 | element 9 |
| 17 | -29.406 | 0.15 | air | asphere |
| 18 | 10.793 | 2.77 | 1.53775 / 74.7 | element 10 |
| 19 | 51.831 | d19 | air |  |
| 20 | -320.813 | 0.5 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 7.958 | d21 | air | asphere |
| 22 | 85.369 | 1.78 | 1.59522 / 67.7 | element 12 |
| 23 | -17.226 | 3.54 | air |  |
| 24 | infinity | 1.99 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.308221 | -2.27857E-05 | -5.093E-08 | -1.02497E-09 | 4.89471E-13 |
| 12 | 0 | 4.44122E-05 | -1.52107E-07 | -1.69322E-10 | 0 |
| 17 | 2.11872 | -2.09168E-05 | 2.24321E-07 | -2.91286E-09 | 2.06505E-11 |
| 20 | 1067.98 | -1.56913E-04 | 2.46927E-06 | -7.24585E-08 | 1.31505E-09 |
| 21 | 0 | -1.65143E-05 | -4.5023E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.88 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.35 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.1 deg, position 1 | 4.3 | mm | 0.086 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.36 | mm | 0.0574 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.35 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.0 deg, position 2 | 4.3 | mm | 0.086 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 30.93 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.35 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.03 deg, position 3 | 4.3 | mm | 0.086 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
