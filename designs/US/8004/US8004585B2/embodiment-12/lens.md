# Zoom lens, 16 elements, 12.251 to 58.5 mm, f/3.6 to 5.7

- lens: US8004585B2/embodiment-12
- source: US8004585B2
- example: Embodiment 12, TABLE-US-00046 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.251 to 58.5
- f_number: 3.6 to 5.7
- half_field_deg: 43.6 to 10.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 12.251
to 58.5 mm at f/3.6 to 5.7, with a half field of 43.6 to 10.35 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.251 | 3.60055 | 43.5988 | 0.8 | 11.2845 | 2.0562 | 6.5213 | 14.233312 |
| 2 | 26.7706 | 5.1005 | 21.8377 | 10.1196 | 4.7436 | 2.3579 | 2.2586 | 27.638391 |
| 3 | 58.4997 | 5.70104 | 10.3518 | 20.3594 | 1.2 | 3.1478 | 1.2271 | 41.547939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 35.2394 | 4.6049 | 1.62299 / 58.1 | element 2 |
| 3 | 146.605 | 0.1 | air |  |
| 4 | 32.9943 | 4.1736 | 1.8042 / 46.5 | element 3 |
| 5 | 121.463 | d5 | air |  |
| 6 | 56.1639 | 1.2 | 1.85976 / 40.5 | element 4, asphere |
| 7 | 8.1233 | 4.3525 | air |  |
| 8 | -21.4565 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 34.6483 | 0.713 | air |  |
| 10 | 22.5917 | 2.5995 | 1.92286 / 20.9 | element 6 |
| 11 | -28.9377 | 0.8386 | air |  |
| 12 | -13.1435 | 0.8 | 1.8042 / 46.5 | element 7 |
| 13 | -30.7566 | d13 | air |  |
| 14 | 19.2357 | 0.7 | 1.81183 / 28.8 | element 8 |
| 15 | 10.7373 | 2.4228 | 1.64139 / 56 | element 9 |
| 16 | -36.3936 | d16 | air | asphere |
| 17 | infinity | 0.8 | air | stop |
| 18 | 14.0644 | 2.4307 | 1.63547 / 59.4 | element 10 |
| 19 | -37.4782 | 0.1 | air |  |
| 20 | 48.448 | 2.0468 | 1.51782 / 55.4 | element 11 |
| 21 | -14.0811 | 0.8 | 1.80429 / 46.4 | element 12 |
| 22 | 13.5004 | d22 | air |  |
| 23 | 18.7784 | 3.5052 | 1.48749 / 70.4 | element 13 |
| 24 | -15.0317 | 0.0998 | air |  |
| 25 | -38.2271 | 1.2 | 1.684 / 31.3 | element 14, asphere |
| 26 | 24.6473 | 0.4743 | air |  |
| 27 | 48.8799 | 3.7352 | 1.56071 / 43.9 | element 15 |
| 28 | -10.2297 | 0.7 | 1.8042 / 46.5 | element 16 |
| 29 | -35.259 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.77145E-05 | -3.2766E-07 | 4.20835E-09 | -3.84294E-11 | 1.53222E-13 |
| 16 | 0 | 3.61692E-05 | -6.05514E-08 | -1.68025E-09 | 0 | 0 |
| 25 | 0 | -9.27327E-05 | -7.61534E-07 | -1.95775E-09 | 2.5842E-10 | -3.50474E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.251 | mm | 0.049 | printed | TABLE-US-00046 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.2328 | mm | 0.0569 | printed | TABLE-US-00046 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.5988 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00046 or the text next to it |
| f_2 | focal length | position 2 | 26.7706 | mm | 0.107 | printed | TABLE-US-00046 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.63772 | mm | 0.111 | printed | TABLE-US-00046 or the text next to it |
| f_3 | focal length | position 3 | 58.4997 | mm | 0.234 | printed | TABLE-US-00046 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.54696 | mm | 0.166 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
