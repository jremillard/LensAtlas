# Zoom lens, 12 elements, 17.505 to 49.241 mm, f/4.64 to 5.96

- lens: US8625202B2/embodiment-3
- source: US8625202B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.505 to 49.241
- f_number: 4.64 to 5.96
- half_field_deg: 34.13 to 11.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, lens barrel, interchangeable
lens apparatus and camera system". It has 12 elements and 5 aspheric surfaces. The focal length is
17.505 to 49.241 mm at f/4.64 to 5.96, with a half field of 34.13 to 11.84 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5046 | 4.63913 | 34.1342 | 0.4 | 16.4817 | 6.3911 | 16.36488 |
| 2 | 29.357 | 5.5368 | 19.9553 | 4.2933 | 8.0591 | 8.5932 | 18.690831 |
| 3 | 49.2408 | 5.95737 | 11.8415 | 8.8469 | 1 | 13.426 | 16.376465 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.2335 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 58.6874 | 4.2005 | 1.54982 / 64.7 | element 2 |
| 3 | -70.0334 | 0.1 | air |  |
| 4 | 21.5613 | 4.0863 | 1.49964 / 69.1 | element 3, asphere |
| 5 | -520.8444 | d5 | air |  |
| 6 | -815.5962 | 0.7 | 1.72916 / 54.7 | element 4 |
| 7 | 13.1676 | 4.176 | air |  |
| 8 | -15.0566 | 0.7 | 1.74993 / 45.4 | element 5, asphere |
| 9 | 25.4995 | 2.5232 | 1.84666 / 23.8 | element 6 |
| 10 | -36.1583 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 8.1141 | 4.4141 | 1.67251 / 51.9 | element 7, asphere |
| 13 | 2562.3994 | 0.1 | air | asphere |
| 14 | 30.5368 | 0.7 | 1.7424 / 30.4 | element 8 |
| 15 | 5.558 | 1.5423 | 1.72364 / 54.9 | element 9 |
| 16 | 10.0047 | d16 | air |  |
| 17 | -21.3085 | 0.8287 | 1.72412 / 36.9 | element 10 |
| 18 | -86.6201 | 1.523 | 1.48749 / 70.4 | element 11 |
| 19 | -46.8788 | 0.4406 | air |  |
| 20 | 51.5549 | 3.0226 | 1.72293 / 54.9 | element 12, asphere |
| 21 | -33.1042 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.03822E-06 | -4.32333E-08 | 3.36354E-10 | -1.61645E-12 |
| 8 | -1.00138 | -1.59898E-05 | -6.99543E-07 | 1.49743E-08 | -1.49297E-10 |
| 12 | 0 | 1.10586E-04 | 5.15005E-06 | 1.47279E-07 | 9.63835E-11 |
| 13 | 0 | 5.88832E-04 | 1.68294E-05 | -7.98898E-08 | 3.71724E-08 |
| 20 | 0 | -1.47283E-05 | 2.33757E-07 | -3.27684E-09 | 1.61999E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5046 | mm | 0.07 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.36381 | mm | 0.0655 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.1342 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 29.357 | mm | 0.117 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.68936 | mm | 0.0748 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 49.2408 | mm | 0.197 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.3745 | mm | 0.0655 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (no ray gets through): no real chief ray through the stop centre reaches
  34.13 deg (strong pupil aberration); the nearest ray lands near 10.9, close to the printed 10.815.
