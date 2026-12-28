# Zoom lens, 11 elements, 4.748 to 91.688 mm, f/2.9 to 4.64

- lens: US8432618B2/embodiment-3
- source: US8432618B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.748 to 91.688
- f_number: 2.9 to 4.64
- half_field_deg: 38.83 to 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.748 to 91.688 mm at f/2.9 to 4.64,
with a half field of 38.83 to 2.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7485 | 2.89958 | 38.8253 | 0.6 | 28.7871 | 4.9487 | 7.2273 | 0.910273 |
| 2 | 30.0011 | 3.70329 | 6.8527 | 21.3268 | 4.7044 | 6.293 | 14.9939 | 0.889049 |
| 3 | 91.6883 | 4.63694 | 2.2306 | 29.9805 | 2.1 | 21.9349 | 4.5485 | 0.888759 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.06365 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.77211 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -359.8534 | 0.15 | air |  |
| 4 | 29.08304 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 70.91069 | d5 | air |  |
| 6 | 161.3924 | 1.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 7.61723 | 3.8344 | air | asphere |
| 8 | -33.7615 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 13.4549 | 0.7486 | air |  |
| 10 | 13.93989 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 218.532 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.74429 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 78.71621 | 2.6 | air |  |
| 15 | 13.2566 | 1.7 | 1.74993 / 45.4 | element 8, asphere |
| 16 | -11.91012 | 0.45 | 1.8061 / 33.3 | element 9 |
| 17 | 9.13979 | d17 | air |  |
| 18 | 16.3954 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -12.741 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -39.24927 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.01434E-05 | -2.07152E-07 | -8.16499E-09 | 5.0093E-11 |
| 7 | 0 | 7.45194E-05 | -2.14902E-06 | 2.34958E-07 | -4.86509E-09 |
| 15 | 0 | -4.76896E-04 | -8.13015E-06 | -6.88452E-07 | 1.23317E-08 |
| 18 | 0 | -2.06222E-05 | 1.34005E-06 | -2.15312E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7485 | mm | 0.019 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91042 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8253 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 30.0011 | mm | 0.12 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88931 | mm | 0.015 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 91.6883 | mm | 0.367 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8899 | mm | 0.0458 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
