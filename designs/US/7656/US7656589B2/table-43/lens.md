# Zoom lens, 12 elements, 4.78 to 45.97 mm, f/3.38 to 5

- lens: US7656589B2/table-43
- source: US7656589B2
- example: Table 43, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 45.97
- f_number: 3.38 to 5
- half_field_deg: 38.37 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.78 to 45.97 mm at f/3.38 to 5,
with a half field of 38.37 to 4.39 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.78 | 3.38 | 38.37 | 0.766 | 15.03 | 3.631 | 3.634 | 0.879207 |
| 2 | 23 | 4.92 | 8.72 | 13.812 | 2.654 | 8.446 | 9.934 | 0.884587 |
| 3 | 45.97 | 5 | 4.39 | 20.16 | 0.8 | 12.882 | 5.52 | 0.893228 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.247 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 26.516 | 3.57 | 1.497 / 81.6 | element 2 |
| 3 | -190.502 | 0.15 | air |  |
| 4 | 21.013 | 2.62 | 1.72916 / 54.7 | element 3 |
| 5 | 47.607 | d5 | air |  |
| 6 | infinity | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.853 | 3.478 | air | asphere |
| 8 | -9.469 | 0.7 | 1.64 / 60.2 | element 5 |
| 9 | 134.781 | 0.282 | air |  |
| 10 | 23.257 | 1.64 | 1.92286 / 20.9 | element 6 |
| 11 | -33.553 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 5.238 | 2.123 | 1.497 / 81.6 | element 7 |
| 14 | 2000 | 1.683 | air |  |
| 15 | 12.868 | 1.5 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -500 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 7.963 | d17 | air |  |
| 18 | 14.67 | 2.4 | 1.48749 / 70.4 | element 10 |
| 19 | -15.86 | 0.67 | 1.84666 / 23.8 | element 11 |
| 20 | -26.034 | d20 | air |  |
| 21 | -65.328 | 1.064 | 1.5168 / 64.2 | element 12 |
| 22 | -15.959 | 1.188 | air | asphere |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.48E-05 | 0 | 0 | 0 |
| 7 | 0 | -4.22E-04 | -1.54E-05 | 1.08E-06 | -7.3E-08 |
| 15 | 0 | -1.18E-03 | -1.78E-05 | -6.66E-06 | 3.1E-07 |
| 22 | 0 | 1.29E-03 | -1.26E-04 | 6.93E-06 | -1.52E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 45.97 | mm | 0.184 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
