# Zoom lens, 16 elements, 10.31 to 19.394 mm, f/4.62 to 5.83

- lens: US12313826B2/example-2
- source: US12313826B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.31 to 19.394
- f_number: 4.62 to 5.83
- half_field_deg: 55.34 to 36.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 16 elements and 3 aspheric surfaces. The focal length
is 10.31 to 19.394 mm at f/4.62 to 5.83, with a half field of 55.34 to 36.39 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 10.31 | 4.625 | 55.344 | 25.062 | 1.457 | 5.723 | 38.108103 |
| 2 | 14.992 | 5.233 | 43.833 | 8.757 | 2.644 | 4.536 | 45.676731 |
| 3 | 19.394 | 5.828 | 36.393 | 0.77 | 3.179 | 4.001 | 53.471325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.2152 | 2.4 | 1.7725 / 49.62 | element 1 |
| 2 | 18.0784 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 12.8098 | 13.5 | air | asphere |
| 4 | 38.7253 | 0.2 | 1.55389 / 38.09 | element 3, asphere |
| 5 | 33.7793 | 1.5 | 1.8061 / 40.97 | element 4 |
| 6 | 15.4957 | 6.413 | air |  |
| 7 | -222.7658 | 1.3 | 1.68348 / 54.8 | element 5 |
| 8 | 47.0349 | 0.1 | air |  |
| 9 | 25.7276 | 4.15 | 1.71736 / 29.57 | element 6 |
| 10 | -234.9661 | d10 | air |  |
| 11 | infinity | 1.1 | air |  |
| 12 | 24.5947 | 2.55 | 1.72825 / 28.38 | element 7 |
| 13 | -16.154 | 0.8 | 1.91082 / 35.25 | element 8 |
| 14 | 27.1775 | 1.92 | air |  |
| 15 | -248.1745 | 1.58 | 1.5168 / 63.88 | element 9 |
| 16 | -25.4538 | 1.455 | air |  |
| 17 | infinity | 1.802 | air | stop |
| 18 | 21.5078 | 3.28 | 1.53172 / 48.78 | element 10 |
| 19 | -15.0998 | 0.9 | 1.91082 / 35.25 | element 11 |
| 20 | -23.4243 | d20 | air |  |
| 21 | -112.1885 | 0.8 | 1.91082 / 35.25 | element 12 |
| 22 | 28.2245 | 0.697 | air |  |
| 23 | 18.6097 | 1.83 | 1.5168 / 63.88 | element 13 |
| 24 | 78.161 | d24 | air |  |
| 25 | -60.8267 | 1.35 | 1.5311 / 55.91 | element 14 |
| 26 | -34.6017 | 0.6 | air | asphere |
| 27 | -134.5982 | 0.8 | 1.91082 / 35.25 | element 15 |
| 28 | 21.0465 | 5.6 | 1.48749 / 70.31 | element 16 |
| 29 | -15.2651 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.961 | -1.1E-05 | -2.98E-08 | 1.59E-10 | 2.68E-13 |
| 4 | -0.792 | -3.6E-06 | 8.87E-08 | 2.1E-10 | -2.3E-13 |
| 26 | 0 | 5.66E-05 | 5.08E-08 | -2.05E-09 | 3.5E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.31 | mm | 0.0412 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.107 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.344 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.992 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.676 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.394 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.47 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- The values labelled 2ω in TABLE 2 (55.344, 43.833, 36.393) are in fact half angles (Y = 14.25 at f
  = 10.31), so they are taken as half fields.
