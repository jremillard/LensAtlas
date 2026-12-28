# Zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82

- lens: US8743471B2/embodiment-1
- source: US8743471B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.82
- half_field_deg: 40.74 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 9 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.82, with a half field of 40.74 to 14.8 degrees. The table gives 3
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
| 1 | 14.4902 | 3.64008 | 40.7383 | 17.0276 | 2.0929 | 6.4825 | 14.198851 |
| 2 | 24.2337 | 5.30432 | 24.2803 | 6.6607 | 6.564 | 7.2449 | 14.198662 |
| 3 | 40.5305 | 5.82465 | 14.804 | 0.6 | 13.4281 | 9.2689 | 14.197471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.4038 | 0.8 | 1.854 / 40.4 | element 1 |
| 2 | 8.7051 | 5.367 | air | asphere |
| 3 | -16.234 | 0.5 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 22.1001 | 1.2267 | 1.94595 / 18 | element 3 |
| 6 | 40.7038 | d6 | air |  |
| 7 | 11.894 | 2.0186 | 1.772 / 50 | element 4, asphere |
| 8 | -1000 | 1 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 25.2782 | 0.6036 | 1.90366 / 31.3 | element 5 |
| 11 | 7.3355 | 2.7496 | 1.497 / 81.6 | element 6 |
| 12 | -33.3068 | 1.5 | air |  |
| 13 | 33.7086 | 1.2 | 1.58144 / 40.9 | element 7 |
| 14 | -92.6243 | d14 | air |  |
| 15 | 89.0187 | 0.4 | 1.772 / 50 | element 8, asphere |
| 16 | 10.65 | d16 | air | asphere |
| 17 | 43.1348 | 3.2014 | 1.772 / 50 | element 9, asphere |
| 18 | -62.4231 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.93817E-05 | -3.76091E-07 | 0 | 0 |
| 3 | 0 | 1.02745E-04 | -2.96307E-06 | 7.20352E-08 | -6.88162E-10 |
| 4 | 0 | 8.27369E-05 | -2.9246E-06 | 6.16726E-08 | -6.12881E-10 |
| 7 | 0 | -4.56841E-05 | 7.79393E-08 | -5.36872E-09 | -1.13968E-09 |
| 8 | 0 | 4.14571E-05 | -3.06241E-08 | -1.38984E-08 | -1.02011E-09 |
| 15 | 0 | 1E-04 | -1.1379E-05 | 3.01367E-07 | -3.11212E-09 |
| 16 | 0 | 1.20867E-04 | -1.18142E-05 | 2.1782E-07 | -1.42329E-09 |
| 17 | 0 | 7.69393E-05 | -9.88168E-07 | 1.17069E-08 | -8.74673E-11 |
| 18 | 0 | 5.55736E-05 | -1.09755E-06 | 1.39235E-08 | -9.84665E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4902 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7383 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.2337 | mm | 0.0969 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40.5305 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
