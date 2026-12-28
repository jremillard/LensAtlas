# Zoom lens, 8 elements, 4.65 to 10.322 mm, f/2.48 to 3.5

- lens: US8537268B2/embodiment-3
- source: US8537268B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 10.322
- f_number: 2.48 to 3.5
- half_field_deg: 49.19 to 24.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 4.65 to 10.322 mm at f/2.48 to 3.5,
with a half field of 49.19 to 24.44 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6502 | 2.48 | 49.1915 | 23.3667 | 2.9646 | 4.1966 | 2.55 | 0.878357 |
| 2 | 6.9287 | 2.87 | 34.9745 | 10.9098 | 2.9961 | 5.3215 | 3.7255 | 0.883357 |
| 3 | 10.322 | 3.5 | 24.4421 | 3.9002 | 1.9334 | 8.586 | 4.4744 | 0.858672 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 2.018 | 1.68966 / 53 | element 1 |
| 2 | 6.734 | 5.75 | air | asphere |
| 3 | 13.795 | 1.594 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 19.277 | d4 | air |  |
| 5 | 7.866 | 1.573 | 1.8047 / 41 | element 3, asphere |
| 6 | -45.606 | 0.704 | air |  |
| 7 | -268.86 | 0.829 | 1.835 / 43 | element 4 |
| 8 | 382.849 | 0.441 | 1.80518 / 25.5 | element 5 |
| 9 | 6.888 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 8.049 | 2.65 | 1.68863 / 52.8 | element 6, asphere |
| 12 | -12.766 | 0.3 | air |  |
| 13 | 36.015 | 0.7 | 1.72825 / 28.3 | element 7 |
| 14 | 6.552 | d14 | air |  |
| 15 | 12.088 | 2.3 | 1.51443 / 63.3 | element 8 |
| 16 | -244.813 | d16 | air | asphere |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.22698 | 1.07714E-04 | 8.55227E-07 | -5.06893E-09 | 5.51366E-11 | 0 |
| 3 | 0 | -3.13513E-05 | 1.0807E-07 | 0 | 0 | 0 |
| 5 | -0.638079 | -3.99372E-06 | -5.89749E-06 | 4.15242E-07 | -1.7789E-08 | 0 |
| 11 | 0 | -5.90024E-04 | 1.0702E-05 | -1.90848E-06 | 1.19941E-07 | 0 |
| 16 | 0 | 6.48889E-05 | 2.05259E-05 | -2.2374E-06 | 9.49245E-08 | -1.48319E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6502 | mm | 0.0186 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8784 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.1915 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 6.9287 | mm | 0.0277 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88341 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 10.322 | mm | 0.0413 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85876 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
