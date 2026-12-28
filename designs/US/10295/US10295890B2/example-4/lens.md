# Zoom lens, 18 elements, 22.77 to 40.08 mm, f/2.1 to 2.4

- lens: US10295890B2/example-4
- source: US10295890B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.77 to 40.08
- f_number: 2.1 to 2.4
- half_field_deg: 30.7 to 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image projection apparatus". It
has 18 elements and 2 aspheric surfaces. The focal length is 22.77 to 40.08 mm at f/2.1 to 2.4, with
a half field of 30.7 to 18.6 degrees. The table gives 2 positions.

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
| 1 | 22.77 | 2.1 | 30.7 | 21.16 | 2.5 | 3.82 | 45.65 | 5.9 | 5.85 | 8.31 |
| 2 | 40.08 | 2.4 | 18.6 | 0.74 | 17.14 | 16 | 6.91 | 2 | 16.73 | 31.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270 | 3 | 1.516 / 64.1 | element 1, asphere |
| 2 | 65.71 | 8.95 | air |  |
| 3 | 51.69 | 3 | 1.773 / 49.6 | element 2, asphere |
| 4 | 32.69 | 19.44 | air |  |
| 5 | -137.73 | 2.1 | 1.497 / 81.5 | element 3 |
| 6 | 76.64 | 10.15 | air |  |
| 7 | -41.61 | 2.5 | 1.497 / 81.5 | element 4 |
| 8 | 5364.3 | 2.01 | air |  |
| 9 | 551.53 | 6.82 | 1.694 / 50.8 | element 5 |
| 10 | -59.65 | d10 | air |  |
| 11 | 83.38 | 5.66 | 1.678 / 55.3 | element 6 |
| 12 | -158.45 | d12 | air |  |
| 13 | 62.98 | 5.86 | 1.717 / 29.5 | element 7 |
| 14 | -116.65 | 1.8 | 1.805 / 25.5 | element 8 |
| 15 | 183.86 | d15 | air |  |
| 16 | -1326.11 | 1.6 | 1.717 / 47.9 | element 9 |
| 17 | 49.68 | d17 | air |  |
| 18 | infinity | 7.2 | air | stop |
| 19 | -34.37 | 1.6 | 1.606 / 43.7 | element 10 |
| 20 | -202.07 | 0.75 | air |  |
| 21 | 104.1 | 5.52 | 1.808 / 22.8 | element 11 |
| 22 | -64.11 | d22 | air |  |
| 23 | -178.62 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 63.04 | 7.28 | 1.516 / 64.1 | element 13 |
| 25 | -60.47 | 1 | air |  |
| 26 | -1070.42 | 8.82 | 1.607 / 56.8 | element 14 |
| 27 | -29.08 | 2 | 1.855 / 24.8 | element 15 |
| 28 | -82.75 | d28 | air |  |
| 29 | 138.88 | 9.8 | 1.439 / 94.7 | element 16 |
| 30 | -43.51 | 2 | air |  |
| 31 | -42.67 | 2.28 | 1.673 / 38.2 | element 17 |
| 32 | -83.96 | d32 | air |  |
| 33 | 82.59 | 3.87 | 1.946 / 18 | element 18 |
| 34 | 269.97 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 9.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.12776E-06 | -3.9773E-09 | 5.40631E-12 | -6.38862E-15 | 5.55757E-18 | -2.7971E-21 | 6.12521E-25 |
| 3 | 0 | -3.6018E-06 | 1.12759E-09 | -6.39085E-13 | -2.79119E-17 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.77 | mm | 0.0911 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 72.5 | mm | 0.29 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 40.08 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 72.5 | mm | 0.29 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop, object distance.
- **Doubtful value** `bf_2` (calculated 72.1257): BF 72.5 is the fixed table distance d34-d37 at the
  2050 mm projection distance; the first reading computes it for infinity.
