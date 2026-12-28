# Zoom lens, 13 elements, 3.956 to 54.221 mm, f/1.64 to 3.65

- lens: US10502937B2/example-10
- source: US10502937B2
- example: Example 10, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.956 to 54.221
- f_number: 1.64 to 3.65
- half_field_deg: 45.65 to 3.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 6 aspheric surfaces. The focal length is
3.956 to 54.221 mm at f/1.64 to 3.65, with a half field of 45.65 to 3.75 degrees. The table gives 3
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
| 1 | 3.956 | 1.637 | 45.65 | 0.879 | 45.78 | 22.839 | 2.103 | 3.599 | 3.367879 |
| 2 | 14.544 | 2.69 | 13.9 | 25.222 | 21.437 | 7.296 | 5.663 | 15.582 | 3.36738 |
| 3 | 54.221 | 3.646 | 3.75 | 45.336 | 1.323 | 1.287 | 19.451 | 7.803 | 3.368206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.417 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 46.016 | 6.2 | 1.497 / 81.54 | element 2 |
| 3 | 180 | 0.242 | air |  |
| 4 | 53.525 | 4.36 | 1.7725 / 49.6 | element 3 |
| 5 | 257.344 | d5 | air |  |
| 6 | 156.973 | 0.836 | 1.83481 / 42.71 | element 4 |
| 7 | 10.6 | 6.576 | air |  |
| 8 | -21.718 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 37.963 | 3.485 | air | asphere |
| 10 | 152.99 | 2.85 | 2.00069 / 25.46 | element 6 |
| 11 | -33.7 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 17.74 | 4.255 | 1.8061 / 40.88 | element 7, asphere |
| 14 | 885.283 | 4.794 | air | asphere |
| 15 | 28.326 | 1.156 | 1.85478 / 24.8 | element 8 |
| 16 | 9.441 | 5.689 | 1.497 / 81.54 | element 9 |
| 17 | -32.954 | d17 | air |  |
| 18 | -1200.813 | 0.6 | 1.51633 / 64.14 | element 10 |
| 19 | 10.811 | d19 | air |  |
| 20 | 16 | 3.972 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -32 | 1.332 | air | asphere |
| 22 | 89.056 | 0.686 | 1.91082 / 35.25 | element 12 |
| 23 | 10.759 | 5.937 | 1.59282 / 68.63 | element 13 |
| 24 | -16.687 | 1.095 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 5.3488E-05 | -8.0252E-07 | 1.7751E-09 |
| 9 | 0 | -3.0539E-06 | -9.1055E-07 | 4.081E-09 |
| 13 | 0 | -2.3097E-06 | 1.8119E-08 | -1.2268E-11 |
| 14 | 0 | 2.7548E-05 | 0 | 0 |
| 20 | 0 | -6.8488E-05 | -5.5672E-08 | 1.9498E-09 |
| 21 | 0 | 1.277E-05 | 2.6558E-23 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.956 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.795 | mm | 0.0192 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.65 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 14.544 | mm | 0.0582 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.795 | mm | 0.0192 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 54.221 | mm | 0.217 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.795 | mm | 0.0271 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
