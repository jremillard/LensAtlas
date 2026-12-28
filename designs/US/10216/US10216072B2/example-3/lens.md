# Zoom lens, 18 elements, 22.71 to 39.97 mm, f/2.4

- lens: US10216072B2/example-3
- source: US10216072B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.71 to 39.97
- f_number: 2.4
- half_field_deg: 30.7 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image projection apparatus". It
has 18 elements and 2 aspheric surfaces. The focal length is 22.71 to 39.97 mm at f/2.4, with a half
field of 30.7 to 18.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2050 from surface 1.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d15 | d17 | d18 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.71 | 2.4 | 30.7 | 48.28 | 1.5 | 2.99 | 38.79 | 2.91 | 13.02 | 0.5 | 2 |
| 2 | 39.97 | 2.4 | 18.7 | 3.6 | 33.91 | 13.04 | 2.96 | 13.32 | 0.5 | 25.7 | 16.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.38 | 2.45 | 1.516 / 64.14 | element 1, asphere |
| 2 | 38.11 | 9.36 | air |  |
| 3 | 71.96 | 2.4 | 1.773 / 49.6 | element 2, asphere |
| 4 | 42.69 | 9.24 | air |  |
| 5 | -331.77 | 2 | 1.497 / 81.54 | element 3 |
| 6 | 89.77 | 13.26 | air |  |
| 7 | -46.7 | 3 | 1.497 / 81.54 | element 4 |
| 8 | -298.55 | 3.79 | air |  |
| 9 | 423.34 | 8.33 | 1.694 / 50.81 | element 5 |
| 10 | -59.29 | d10 | air |  |
| 11 | 78.23 | 5.78 | 1.678 / 55.34 | element 6 |
| 12 | -462.24 | d12 | air |  |
| 13 | 48.97 | 6.6 | 1.717 / 29.52 | element 7 |
| 14 | -89.87 | 1.9 | 1.805 / 25.46 | element 8 |
| 15 | 67.11 | d15 | air |  |
| 16 | 161.42 | 1.8 | 1.717 / 47.93 | element 9 |
| 17 | 42.26 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -44.03 | 1.8 | 1.606 / 43.71 | element 10 |
| 20 | -131.54 | 1 | air |  |
| 21 | 183.3 | 4.15 | 1.808 / 22.76 | element 11 |
| 22 | -66.3 | d22 | air |  |
| 23 | -499.69 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 58.38 | 5.41 | 1.516 / 64.14 | element 13 |
| 25 | -83.92 | 0.75 | air |  |
| 26 | -569.37 | 5.84 | 1.607 / 56.82 | element 14 |
| 27 | -32.52 | 1.93 | 1.855 / 24.8 | element 15 |
| 28 | -135.34 | d28 | air |  |
| 29 | 142.74 | 9.56 | 1.439 / 94.66 | element 16 |
| 30 | -46.02 | 2 | air |  |
| 31 | -45.83 | 2.3 | 1.673 / 38.15 | element 17 |
| 32 | -63.5 | d32 | air |  |
| 33 | 81.22 | 3.56 | 1.946 / 18 | element 18 |
| 34 | 203.31 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 11.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.62775E-06 | -3.46421E-09 | 5.04723E-12 | -6.63877E-15 | 8.32186E-18 | -6.4123E-21 | 2.40865E-24 |
| 3 | 0 | -3.87324E-06 | 1.90376E-10 | 7.15252E-13 | -1.37458E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.71 | mm | 0.0908 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 74.1 | mm | 0.296 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.97 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 74.1 | mm | 0.296 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop, object distance.
- The zoom spacings are printed for a projection distance of 2050 mm (entered here as measured from
  surface 1). The printed BF is the fixed sum of the distances behind surface 34.
- **Doubtful value** `bf_2` (calculated 73.7378): printed BF 74.1 is the fixed table sum (74.12);
  the value compared is the infinity back focus at tele (73.74), while at 2050 mm the focus stays
  put over the zoom.
