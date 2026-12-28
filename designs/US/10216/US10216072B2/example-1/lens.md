# Zoom lens, 18 elements, 22.75 to 39.94 mm, f/2.6 to 2.97

- lens: US10216072B2/example-1
- source: US10216072B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.75 to 39.94
- f_number: 2.6 to 2.97
- half_field_deg: 30.7 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image projection apparatus". It
has 18 elements and 2 aspheric surfaces. The focal length is 22.75 to 39.94 mm at f/2.6 to 2.97,
with a half field of 30.7 to 18.7 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d12 | d15 | d17 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.75 | 2.6 | 30.7 | 29.53 | 2.51 | 3.93 | 42.49 | 5.78 | 6.94 | 7.76 |
| 2 | 39.94 | 2.97 | 18.7 | 6.71 | 19.1 | 15.47 | 5.96 | 2 | 19.27 | 30.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 269.66 | 3 | 1.516 / 64.1 | element 1, asphere |
| 2 | 53.82 | 9.1 | air |  |
| 3 | 46.93 | 3 | 1.773 / 49.6 | element 2, asphere |
| 4 | 32.6 | 15.17 | air |  |
| 5 | -168.33 | 2.1 | 1.497 / 81.5 | element 3 |
| 6 | 82.31 | 10.17 | air |  |
| 7 | -43.6 | 2 | 1.497 / 81.5 | element 4 |
| 8 | 409.66 | 2 | air |  |
| 9 | 283.69 | 6.6 | 1.694 / 50.8 | element 5 |
| 10 | -65.53 | d10 | air |  |
| 11 | 90.91 | 5.3 | 1.678 / 55.3 | element 6 |
| 12 | -147.87 | d12 | air |  |
| 13 | 65.53 | 5.9 | 1.717 / 29.5 | element 7 |
| 14 | -100.81 | 1.9 | 1.805 / 25.5 | element 8 |
| 15 | 251.33 | d15 | air |  |
| 16 | -656.56 | 1.6 | 1.717 / 47.9 | element 9 |
| 17 | 50.86 | d17 | air |  |
| 18 | infinity | 7.2 | air | stop |
| 19 | -34.87 | 1.6 | 1.606 / 43.7 | element 10 |
| 20 | -193.81 | 0.75 | air |  |
| 21 | 111.02 | 5.4 | 1.808 / 22.8 | element 11 |
| 22 | -65.81 | d22 | air |  |
| 23 | -339.98 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 56.76 | 7.7 | 1.516 / 64.1 | element 13 |
| 25 | -56.76 | 1.03 | air |  |
| 26 | -232.28 | 8.2 | 1.607 / 56.8 | element 14 |
| 27 | -29.11 | 2 | 1.855 / 24.8 | element 15 |
| 28 | -83.7 | d28 | air |  |
| 29 | 128.06 | 9.3 | 1.439 / 94.7 | element 16 |
| 30 | -45.05 | 2 | air |  |
| 31 | -44.43 | 2.4 | 1.673 / 38.2 | element 17 |
| 32 | -85.14 | d32 | air |  |
| 33 | 78.89 | 3.8 | 1.946 / 18 | element 18 |
| 34 | 221.59 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 9.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.59393E-06 | -4.4372E-09 | 5.58718E-12 | -6.07763E-15 | 5.10934E-18 | -2.58504E-21 | 5.88571E-25 |
| 3 | 0 | -3.84698E-06 | 1.10923E-09 | -6.65578E-13 | -2.22195E-16 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 72.6 | mm | 0.29 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 39.94 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 72.6 | mm | 0.29 | printed | TABLE-US-00001 or the text next to it |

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
- **Doubtful value** `bf_2` (calculated 72.2305): printed BF 72.6 is the fixed table sum (72.57);
  the value compared is the infinity back focus at tele (72.23), while at 2050 mm the focus stays
  put over the zoom.
