# Zoom lens, 18 elements, 71.806 to 195.372 mm, f/4.12

- lens: US9880374B2/embodiment-4
- source: US9880374B2
- example: Embodiment 4, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.806 to 195.372
- f_number: 4.12
- half_field_deg: 16.4 to 5.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 18
elements and 2 aspheric surfaces. The focal length is 71.806 to 195.372 mm at f/4.12, with a half
field of 16.4 to 5.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d7 | d14 | d24 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.806 | 4.12 | 16.401 | 7.218 | 13.623 | 33.673 | 2.579 | 14.852 | 45.849 |
| 2 | 119.996 | 4.12 | 9.69 | 17.697 | 20.629 | 16.188 | 7.812 | 14.169 | 41.299 |
| 3 | 195.372 | 4.12 | 5.914 | 24.184 | 28.383 | 1.947 | 11.844 | 13.51 | 37.926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.28 | 2 | 1.9229 / 20.88 | element 1 |
| 2 | 84.483 | 7.265 | 1.497 / 81.61 | element 2 |
| 3 | -318.936 | 0.2 | air |  |
| 4 | 79.568 | 4.528 | 1.437 / 95.1 | element 3 |
| 5 | 208.64 | d5 | air |  |
| 6 | 191.967 | 3 | 1.9229 / 20.88 | element 4 |
| 7 | 606.119 | d7 | air |  |
| 8 | 2036.537 | 1.2 | 1.8042 / 46.5 | element 5 |
| 9 | 40.219 | 2.619 | air |  |
| 10 | -115.663 | 1.2 | 1.881 / 40.14 | element 6 |
| 11 | 25.723 | 5.038 | 1.9212 / 23.96 | element 7 |
| 12 | -200.398 | 1.523 | air |  |
| 13 | -42.347 | 1.2 | 1.881 / 40.14 | element 8 |
| 14 | -151.512 | d14 | air |  |
| 15 | 46.916 | 3.821 | 2.001 / 29.13 | element 9 |
| 16 | -762.265 | 3.658 | air |  |
| 17 | infinity | 2.495 | air | stop |
| 18 | 38.658 | 5.601 | 1.5688 / 56.04 | element 10 |
| 19 | -46.05 | 1.5 | 1.9212 / 23.96 | element 11 |
| 20 | 36.713 | 2.934 | air |  |
| 21 | 34.325 | 5.651 | 1.4971 / 81.56 | element 12, asphere |
| 22 | -44.217 | 0.2 | air | asphere |
| 23 | 61.603 | 1.635 | 2.0006 / 25.46 | element 13 |
| 24 | 126.458 | d24 | air |  |
| 25 | -204.037 | 2.564 | 1.9212 / 23.96 | element 14 |
| 26 | -27.306 | 1 | 2.001 / 29.13 | element 15 |
| 27 | 33.79 | d27 | air |  |
| 28 | 84.173 | 7.128 | 1.5688 / 56.04 | element 16 |
| 29 | -34.167 | 0.386 | air |  |
| 30 | 103.74 | 3.198 | 1.8467 / 23.78 | element 17 |
| 31 | -110.128 | 5.662 | air |  |
| 32 | -48.081 | 1.5 | 1.8348 / 42.72 | element 18 |
| 33 | 55.096 | d33 | air |  |
| 34 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -6.8057E-06 | -2.8145E-09 | 3.4424E-12 | 1.4222E-14 |
| 22 | 0 | 3.6351E-06 | -4.9846E-09 | -7.9971E-12 | 5.7322E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.806 | mm | 0.287 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 48.495 | mm | 0.194 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.401 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 119.996 | mm | 0.48 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 43.945 | mm | 0.176 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.69 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 195.372 | mm | 0.781 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.572 | mm | 0.162 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.914 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
