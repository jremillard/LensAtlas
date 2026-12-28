# Zoom lens, 8 elements, 4.64 to 10.299 mm, f/2.07 to 2.63

- lens: US8537268B2/embodiment-2
- source: US8537268B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 10.299
- f_number: 2.07 to 2.63
- half_field_deg: 49.43 to 24.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.64 to 10.299 mm at f/2.07 to 2.63,
with a half field of 49.43 to 24.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6399 | 2.07 | 49.4321 | 23.717 | 2.0017 | 5.0003 | 2.55 | 0.881381 |
| 2 | 6.9129 | 2.29 | 35.2212 | 11.5906 | 1.9854 | 6.3431 | 3.5045 | 0.887151 |
| 3 | 10.2992 | 2.63 | 24.7264 | 3.467 | 1.4553 | 8.1913 | 5.1991 | 0.874544 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.729 | 1.915 | 1.68966 / 53 | element 1 |
| 2 | 6.506 | 5.548 | air | asphere |
| 3 | 12.445 | 1.668 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 16.85 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 10.151 | 1.404 | 1.8047 / 41 | element 3, asphere |
| 7 | 50.08 | 1.018 | air |  |
| 8 | 20.766 | 1.376 | 1.835 / 43 | element 4 |
| 9 | -135.524 | 0.4 | 1.80518 / 25.5 | element 5 |
| 10 | 8.58 | d10 | air |  |
| 11 | 8.135 | 2.596 | 1.68863 / 52.8 | element 6, asphere |
| 12 | -20.122 | 0.3 | air |  |
| 13 | 16.023 | 0.724 | 1.72825 / 28.3 | element 7 |
| 14 | 6.262 | d14 | air |  |
| 15 | 12.028 | 2.082 | 1.51443 / 63.3 | element 8, asphere |
| 16 | 257.773 | d16 | air | asphere |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.889541 | 3.99666E-05 | 1.70635E-07 | 7.94855E-09 | -1.19853E-11 | 0 |
| 3 | 0 | -2.98869E-05 | 0 | 0 | 0 | 0 |
| 6 | -0.558335 | 1.94814E-06 | -1.25348E-06 | -1.13996E-09 | 3.40693E-10 | 0 |
| 11 | 0 | -3.87944E-04 | 8.43364E-08 | -6.23411E-08 | 5.24843E-10 | 0 |
| 15 | 0 | -7.19125E-05 | 0 | 0 | 0 | 0 |
| 16 | 0 | 1.04407E-05 | 7.96592E-06 | -8.57725E-07 | 3.18421E-08 | -4.36684E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6399 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88142 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.4321 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 6.9129 | mm | 0.0277 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8872 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 10.2992 | mm | 0.0412 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87461 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
