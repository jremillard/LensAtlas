# Zoom lens, 17 elements, 3.71 to 315 mm, f/3.3 to 7.5

- lens: US9453992B2/example-5
- source: US9453992B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 315
- f_number: 3.3 to 7.5
- half_field_deg: 40.59 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 2 aspheric surfaces. The focal length is 3.71 to 315 mm at f/3.3 to
7.5, with a half field of 40.59 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 3.3 | 40.59 | 0.75 | 32.25 | 12.89 | 4.22 | 7.43 |
| 2 | 36.83 | 4.99 | 6.01 | 45.29 | 1.05 | 5.37 | 12.07 | 29.03 |
| 3 | 315 | 7.5 | 0.7 | 72.12 | 0.28 | 0.28 | 37.62 | 5.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.837 | 1.45 | 1.883 / 40.8 | element 1 |
| 2 | 51.407 | 5.2 | 1.497 / 81.5 | element 2 |
| 3 | 675.039 | 0.05 | air |  |
| 4 | 56.369 | 4.55 | 1.48563 / 85.2 | element 3 |
| 5 | 350.249 | 0.05 | air |  |
| 6 | 71.536 | 2.95 | 1.59282 / 68.6 | element 4 |
| 7 | 227.523 | d7 | air |  |
| 8 | 154.193 | 0.75 | 1.883 / 40.8 | element 5 |
| 9 | 8.101 | 3.7 | air |  |
| 10 | 71.49 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 20.523 | 1.72 | air |  |
| 12 | -34.213 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 55.649 | 0.1 | air |  |
| 14 | 20.373 | 2 | 1.95906 / 17.5 | element 8 |
| 15 | -177.406 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.761 | 2.9 | 1.55332 / 71.7 | element 9, asphere |
| 18 | 1343.314 | 0.94 | air | asphere |
| 19 | 15.16 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 10.507 | 0.52 | air |  |
| 21 | 16.852 | 0.6 | 2.0033 / 28.3 | element 11 |
| 22 | 10.656 | 2.95 | 1.497 / 81.5 | element 12 |
| 23 | -16.918 | 2.69 | air |  |
| 24 | 228.68 | 0.5 | 1.7859 / 44.2 | element 13 |
| 25 | 11 | 1.2 | 1.69895 / 30.1 | element 14 |
| 26 | 21.159 | d26 | air |  |
| 27 | 24.6 | 3.2 | 1.51823 / 58.9 | element 15 |
| 28 | -13.067 | 0.5 | 2.00069 / 25.5 | element 16 |
| 29 | -19.215 | d29 | air |  |
| 30 | -35 | 1 | 1.51633 / 64.1 | element 17 |
| 31 | infinity | 0.49 | air |  |
| 32 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -1.07569 | 2.92492E-05 | -2.00935E-07 |
| 18 | 0 | 6.74353E-05 | -5.86495E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from surface 31, plane plates counted as thickness / index | position 1 | 1.32 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 36.83 | mm | 0.147 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from surface 31, plane plates counted as thickness / index | position 2 | 1.32 | mm | 0.0184 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 315 | mm | 1.26 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from surface 31, plane plates counted as thickness / index | position 3 | 1.32 | mm | 0.158 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, surface of
  the back focus.
- Back focus 1.32 is counted as an air length from surface 31, the plane rear face of the last lens.
- **Doubtful value** `bf_2` (calculated 1.29347): paraxial air length from surface 31 is 1.293
  against 1.32 (positions 1 and 3 give 1.319 and 1.324), probably rounding of the printed spacings.
