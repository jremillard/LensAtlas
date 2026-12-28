# Zoom lens, 17 elements, 11.3 to 23.9 mm, f/4.08 to 4.12

- lens: US12461348B2/example-3
- source: US12461348B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.3 to 23.9
- f_number: 4.08 to 4.12
- half_field_deg: 59.29 to 42.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 5 aspheric surfaces. The focal length is 11.3 to 23.9 mm at f/4.08
to 4.12, with a half field of 59.29 to 42.15 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d11 | d13 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.3 | 4.08 | 59.29 | 24 | 2.1 | 3.77 | 1.36 | 14.54 |
| 2 | 16.61 | 4.08 | 52.49 | 10.61 | 2.3 | 3.57 | 12.39 | 12.8 |
| 3 | 23.9 | 4.12 | 42.15 | 2.2 | 2.09 | 3.78 | 26.7 | 10.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.54 | 2 | 1.7645 / 49.1 | element 1, asphere |
| 2 | 17.538 | 12 | air | asphere |
| 3 | 27.845 | 1 | 2.0509 / 26.9 | element 2 |
| 4 | 17.335 | 12.15 | air |  |
| 5 | -102.534 | 1 | 1.497 / 81.5 | element 3 |
| 6 | 24.557 | 4.63 | air |  |
| 7 | -163.874 | 1.4 | 1.834 / 37.2 | element 4 |
| 8 | -79.091 | 0.8 | 1.43875 / 94.7 | element 5 |
| 9 | 23.675 | 5.93 | 1.883 / 40.8 | element 6 |
| 10 | 685.207 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 73.782 | 1.5 | 1.85025 / 30.1 | element 7 |
| 13 | -353.985 | d13 | air |  |
| 14 | 22.242 | 0.5 | 1.963 / 24.1 | element 8 |
| 15 | 10.175 | 6.3 | 1.883 / 40.8 | element 9 |
| 16 | 40.767 | 0.92 | air |  |
| 17 | -465.076 | 0.5 | 1.91082 / 35.2 | element 10 |
| 18 | 10.734 | 4.46 | 1.86966 / 20 | element 11 |
| 19 | 30.913 | 0.1 | air |  |
| 20 | 17.32 | 4.7 | 1.43875 / 94.7 | element 12 |
| 21 | -61.628 | 0.1 | air | asphere |
| 22 | 17.378 | 0.5 | 2.0509 / 26.9 | element 13 |
| 23 | 11.257 | 7.57 | 1.43875 / 94.7 | element 14 |
| 24 | -32.482 | 1.49 | air |  |
| 25 | 27.69 | 0.9 | 1.883 / 40.8 | element 15 |
| 26 | 20.124 | 5.98 | air |  |
| 27 | -29.24 | 1.2 | 1.854 / 40.4 | element 16, asphere |
| 28 | -43.741 | d28 | air | asphere |
| 29 | -130.532 | 6.39 | 1.497 / 81.5 | element 17 |
| 30 | -34.115 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.58771E-07 | -1.77995E-08 | 4.41109E-11 | -6.23317E-14 | 4.47696E-17 | -1.40227E-20 |
| 2 | -0.815972 | 8.81718E-06 | -1.49702E-08 | -1.54936E-11 | 2.29531E-13 | -5.29361E-16 | 3.75849E-19 |
| 21 | 0 | 1.8512E-05 | -1.09055E-07 | 4.00606E-10 | -1.62869E-11 | 9.72903E-14 | 0 |
| 27 | 0 | 3.73139E-05 | -5.43373E-07 | 2.13025E-09 | -2.5723E-11 | 1.92965E-13 | 0 |
| 28 | 0 | 5.0775E-05 | -4.0062E-07 | 1.66532E-10 | 4.59683E-12 | 8.96637E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.54 | mm | 0.0582 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.29 deg, position 1 | 19.02 | mm | 0.38 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.61 | mm | 0.0664 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.8 | mm | 0.0512 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 52.49 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.9 | mm | 0.0956 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.54 | mm | 0.0422 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.15 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 17.1045), `ih_2` (calculated 20.8983), `ih_3` (calculated
  21.1886): the printed height is that without distortion.
