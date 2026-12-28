# Zoom lens, 15 elements, 14.42 to 43.661 mm, f/3.58 to 5.83

- lens: US8004585B2/embodiment-6
- source: US8004585B2
- example: Embodiment 6, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 43.661
- f_number: 3.58 to 5.83
- half_field_deg: 40.49 to 14.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 2 aspheric surfaces. The focal length is 14.42
to 43.661 mm at f/3.58 to 5.83, with a half field of 40.49 to 14.15 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4201 | 3.58227 | 40.4947 | 0.4 | 3.3746 | 12.4637 | 15.062118 |
| 2 | 25.0932 | 4.87586 | 24.4473 | 6.3 | 3.2765 | 5.1046 | 25.570498 |
| 3 | 43.6607 | 5.83037 | 14.1473 | 21.4205 | 4.554 | 1.6 | 31.849319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.0708 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.7906 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 25.7906 | 7.2879 | 1.8042 / 46.5 | element 3 |
| 4 | 149.7193 | d4 | air |  |
| 5 | 53.821 | 0.7 | 1.90366 / 31.3 | element 4 |
| 6 | 9.3873 | 4.8582 | air |  |
| 7 | -37.126 | 1.2 | 1.8047 / 41 | element 5 |
| 8 | 32.3006 | 1.1355 | air | asphere |
| 9 | 21.7913 | 3.0718 | 1.92286 / 20.9 | element 6 |
| 10 | -42.2359 | d10 | air |  |
| 11 | -35.4846 | 0.7 | 1.8061 / 33.3 | element 7 |
| 12 | 145.2299 | d12 | air |  |
| 13 | 150.9684 | 1.4028 | 1.8042 / 46.5 | element 8 |
| 14 | -112.8426 | 1.1 | air |  |
| 15 | 12.6253 | 3.2001 | 1.7433 / 49.2 | element 9 |
| 16 | -21.4016 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -21.4016 | 0.9221 | 1.84666 / 23.8 | element 11 |
| 18 | 149.2341 | 1.2746 | air |  |
| 19 | infinity | 6.5464 | air | stop |
| 20 | 29.1207 | 2.5041 | 1.51443 / 63.3 | element 12, asphere |
| 21 | -7.4652 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -7.4652 | 0.7 | 1.8042 / 46.5 | element 14 |
| 23 | 48.7661 | 5.5135 | air |  |
| 24 | 26.793 | 2.9461 | 1.48749 / 70.4 | element 15 |
| 25 | -43.2702 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -6.79186E-06 | 2.75874E-07 | -8.27389E-09 | 6.56929E-11 |
| 20 | 0 | -1.25292E-04 | -3.82479E-06 | 3.46565E-07 | -1.23309E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4201 | mm | 0.0577 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.06249 | mm | 0.0602 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4947 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 25.0932 | mm | 0.1 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.5711 | mm | 0.102 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 43.6607 | mm | 0.175 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.85013 | mm | 0.127 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
