# Zoom lens, 18 elements, 22.75 to 39.95 mm, f/2.1 to 2.4

- lens: US10216072B2/example-2
- source: US10216072B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.75 to 39.95
- f_number: 2.1 to 2.4
- half_field_deg: 30.7 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image projection apparatus". It
has 18 elements and 2 aspheric surfaces. The focal length is 22.75 to 39.95 mm at f/2.1 to 2.4, with
a half field of 30.7 to 18.7 degrees. The table gives 2 positions.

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
| 1 | 22.75 | 2.1 | 30.7 | 29.57 | 2.74 | 3.82 | 42.51 | 5.46 | 7 | 8.25 |
| 2 | 39.95 | 2.4 | 18.7 | 6.71 | 19.29 | 15.2 | 5.9 | 2 | 18.81 | 31.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270 | 3 | 1.516 / 64.1 | element 1, asphere |
| 2 | 55.1 | 9.15 | air |  |
| 3 | 47.76 | 3 | 1.773 / 49.6 | element 2, asphere |
| 4 | 32.52 | 15.12 | air |  |
| 5 | -165.03 | 2.1 | 1.497 / 81.5 | element 3 |
| 6 | 85.07 | 9.92 | air |  |
| 7 | -43.38 | 2 | 1.497 / 81.5 | element 4 |
| 8 | 410.26 | 2 | air |  |
| 9 | 295.69 | 6.57 | 1.694 / 50.8 | element 5 |
| 10 | -65.07 | d10 | air |  |
| 11 | 90.37 | 5.27 | 1.678 / 55.3 | element 6 |
| 12 | -149.07 | d12 | air |  |
| 13 | 65.54 | 5.78 | 1.717 / 29.5 | element 7 |
| 14 | -105.92 | 1.82 | 1.805 / 25.5 | element 8 |
| 15 | 265.23 | d15 | air |  |
| 16 | -535.15 | 1.6 | 1.717 / 47.9 | element 9 |
| 17 | 51.25 | d17 | air |  |
| 18 | infinity | 7.21 | air | stop |
| 19 | -34.79 | 1.6 | 1.606 / 43.7 | element 10 |
| 20 | -207.38 | 0.75 | air |  |
| 21 | 109.65 | 5.47 | 1.808 / 22.8 | element 11 |
| 22 | -64.52 | d22 | air |  |
| 23 | -318.9 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 57.21 | 7.66 | 1.516 / 64.1 | element 13 |
| 25 | -57.21 | 1.02 | air |  |
| 26 | -230.21 | 8.2 | 1.607 / 56.8 | element 14 |
| 27 | -28.77 | 2 | 1.855 / 24.8 | element 15 |
| 28 | -83.44 | d28 | air |  |
| 29 | 131.5 | 9.66 | 1.439 / 94.7 | element 16 |
| 30 | -44.09 | 2 | air |  |
| 31 | -43.36 | 2.1 | 1.673 / 38.2 | element 17 |
| 32 | -81.27 | d32 | air |  |
| 33 | 77.43 | 3.82 | 1.946 / 18 | element 18 |
| 34 | 210.39 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 9.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.50043E-06 | -4.30592E-09 | 5.6026E-12 | -6.3866E-15 | 5.58265E-18 | -2.90423E-21 | 6.72507E-25 |
| 3 | 0 | -3.76733E-06 | 1.00492E-09 | -5.47304E-13 | -2.42846E-16 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 72.6 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 39.95 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 72.6 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |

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
- **Doubtful value** `bf_2` (calculated 72.2537): printed BF 72.6 is the fixed table sum (72.56);
  the value compared is the infinity back focus at tele (72.25), while at 2050 mm the focus stays
  put over the zoom.
