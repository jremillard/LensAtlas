# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8611019B2/embodiment-3
- source: US8611019B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.63 to 14.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 10 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.63 to 14.97 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64064 | 40.6327 | 15.9226 | 3.2285 | 5.8973 | 14.19931 |
| 2 | 24.234 | 5.30504 | 24.5544 | 6.4243 | 7.462 | 7.3296 | 14.199242 |
| 3 | 40.5304 | 5.82484 | 14.9738 | 0.6 | 14.3877 | 8.8907 | 14.199068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0492 | 0.8 | 1.854 / 40.4 | element 1, asphere |
| 2 | 9.2353 | 5.4538 | air | asphere |
| 3 | -16.403 | 0.6 | 1.587 / 59.6 | element 2, asphere |
| 4 | 80.201 | 0.2 | air | asphere |
| 5 | 18.4228 | 1.1756 | 2.00272 / 19.3 | element 3 |
| 6 | 28.2608 | d6 | air |  |
| 7 | 11.6316 | 1.8732 | 1.7555 / 45.6 | element 4, asphere |
| 8 | 106.4204 | 1.1146 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 20.6144 | 0.4 | 1.90366 / 31.3 | element 5 |
| 11 | 7.4922 | 2.9248 | 1.497 / 81.6 | element 6 |
| 12 | -28.6148 | 0.5 | air |  |
| 13 | 29.5506 | 1.3 | 1.56732 / 42.8 | element 7 |
| 14 | -124.1931 | d14 | air |  |
| 15 | 37.9797 | 0.4 | 1.81 / 41 | element 8, asphere |
| 16 | 9.0285 | d16 | air | asphere |
| 17 | 64.3057 | 3.5793 | 1.7555 / 45.6 | element 9, asphere |
| 18 | -35.9647 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 7.0847E-07 | 0 | 0 |
| 2 | 0 | -2.48204E-05 | 1.06655E-07 | 1.00477E-08 | 5.5607E-11 |
| 3 | 0 | -1.76159E-05 | 3.45796E-07 | 2.23873E-08 | -2.37117E-10 |
| 4 | 0 | 0 | 1.20476E-06 | 0 | 0 |
| 7 | 0 | -3.50363E-05 | -5.66078E-07 | 2.33699E-08 | -2.28748E-09 |
| 8 | 0 | 5.69539E-05 | -8.34725E-07 | 1.73616E-08 | -2.32162E-09 |
| 15 | 0 | -2.83984E-04 | 1.62802E-07 | -1.03191E-08 | 7.16312E-10 |
| 16 | 0 | -2.72867E-04 | -2.84701E-06 | 0 | 0 |
| 17 | 0 | 4.75592E-05 | -1.19058E-07 | 0 | 0 |
| 18 | 0 | -9.33812E-06 | 4.8566E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6327 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 40.5304 | mm | 0.162 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
