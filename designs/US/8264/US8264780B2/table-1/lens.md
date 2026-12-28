# Zoom lens, 9 elements, 3.67 to 43.99 mm, f/3.1 to 7.3

- lens: US8264780B2/table-1
- source: US8264780B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.67 to 43.99
- f_number: 3.1 to 7.3
- half_field_deg: 42.8 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 6 aspheric surfaces. The focal length is 3.67 to 43.99 mm at f/3.1 to 7.3, with a half
field of 42.8 to 3.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.67 | 3.1 | 42.8 | 0.5 | 10.046 | 2 | 2.354 | 0.589 |
| 2 | 14.21 | 5.1 | 10.9 | 10.955 | 4.242 | 8.466 | 1.375 | 0.590492 |
| 3 | 43.99 | 7.3 | 3.6 | 17.063 | 0.5 | 14.751 | 2 | 0.582844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.396 | 0.75 | 1.92286 / 20.9 | element 1 |
| 2 | 12.536 | 0.38 | air |  |
| 3 | 13.919 | 2.743 | 1.59282 / 68.6 | element 2 |
| 4 | -485.244 | d4 | air |  |
| 5 | -272.42 | 0.55 | 1.83481 / 42.7 | element 3 |
| 6 | 4.632 | 1.377 | air |  |
| 7 | 94.355 | 0.5 | 1.755 / 52.3 | element 4 |
| 8 | 5.257 | 0.1 | air |  |
| 9 | 4.828 | 1.389 | 1.82115 / 24.1 | element 5, asphere |
| 10 | 19.861 | d10 | air | asphere |
| 11 | infinity | 0.15 | air | stop |
| 12 | 4.152 | 1.188 | 1.497 / 81.6 | element 6, asphere |
| 13 | -7.828 | 0.1 | air | asphere |
| 14 | 3.084 | 0.929 | 1.48749 / 70.4 | element 7 |
| 15 | 6.818 | 0.699 | 1.90366 / 31.3 | element 8 |
| 16 | 2.384 | d16 | air |  |
| 17 | 18 | 1.383 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -20.999 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.56 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.221E-03 | 1.181E-05 | -1.633E-06 | -1.16E-06 |
| 10 | 0 | -1.298E-03 | 1.286E-04 | -2.066E-05 | 0 |
| 12 | -1 | -9.3E-04 | 1.325E-04 | 2.237E-05 | 0 |
| 13 | 0 | 6.02E-04 | 1.132E-04 | 2.562E-05 | 0 |
| 17 | 0 | 1.076E-03 | -5.826E-05 | 4.196E-06 | -2.137E-07 |
| 18 | 0 | 1.437E-03 | -1.688E-04 | 1.458E-05 | -5.809E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.67 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.8 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.21 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.00711 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.9 deg, position 2 | 2.8 | mm | 0.056 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 43.99 | mm | 0.176 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.022 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.6 deg, position 3 | 2.8 | mm | 0.056 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
