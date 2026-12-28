# Zoom lens, 17 elements, 16 to 130 mm, f/3.61 to 6.49

- lens: US10222594B2/embodiment-2
- source: US10222594B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 130
- f_number: 3.61 to 6.49
- half_field_deg: 40.48 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 4 aspheric surfaces. The focal length is 16 to 130 mm at
f/3.61 to 6.49, with a half field of 40.48 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d24 | d27 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16 | 3.61 | 40.48 | 0.85 | 24.11 | 2.85 | 2.78 | 1.55 | 10.41 | 0.8 | 7.06 |
| 2 | 45.1 | 5.63 | 16.85 | 15.57 | 8.34 | 2.11 | 3.53 | 3.27 | 8.7 | 17.44 | 6.46 |
| 3 | 130 | 6.49 | 6 | 42.38 | 1.5 | 2.95 | 2.68 | 1.47 | 10.5 | 22.74 | 12.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.598 | 1.6 | 1.91082 / 35.3 | element 1 |
| 2 | 49.39 | 7.24 | 1.497 / 81.5 | element 2 |
| 3 | 3110.925 | 0.15 | air |  |
| 4 | 47.032 | 5.12 | 1.59522 / 67.7 | element 3 |
| 5 | 333.551 | d5 | air |  |
| 6 | 64.496 | 1.1 | 1.95375 / 32.3 | element 4 |
| 7 | 13.123 | 6.72 | air |  |
| 8 | -30.219 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 47.606 | 0.15 | air |  |
| 10 | 27.687 | 4.56 | 1.84666 / 23.9 | element 6 |
| 11 | -32.439 | 0.88 | air |  |
| 12 | -20.371 | 0.85 | 1.6968 / 55.5 | element 7 |
| 13 | -68.001 | d13 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 13.424 | 4.69 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -62.764 | 0.53 | air | asphere |
| 17 | 25.857 | 1.1 | 1.83481 / 42.7 | element 9 |
| 18 | 13.184 | d18 | air |  |
| 19 | 33.061 | 0.6 | 1.90366 / 31.3 | element 10 |
| 20 | 12.557 | 3.03 | 1.6968 / 55.5 | element 11 |
| 21 | -75.746 | d21 | air |  |
| 22 | 67.371 | 3.29 | 1.51633 / 64.1 | element 12 |
| 23 | -13.634 | 0.78 | 2.00069 / 25.5 | element 13 |
| 24 | -17.618 | d24 | air |  |
| 25 | 75.645 | 1.47 | 1.89286 / 20.4 | element 14 |
| 26 | -91.801 | 0.78 | 1.74951 / 35.3 | element 15 |
| 27 | 15.793 | d27 | air |  |
| 28 | -12.973 | 1.8 | 1.5311 / 55.9 | element 16, asphere |
| 29 | -22.776 | d29 | air | asphere |
| 30 | -80.004 | 2.67 | 1.762 / 40.1 | element 17 |
| 31 | -33.995 | d31 | air |  |
| 32 | infinity | 1 | 1.544 / 60 |  |
| 33 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -4.02487E-05 | -1.91839E-07 | 4.50566E-09 | -3.01189E-11 |
| 16 | 0 | 4.45744E-05 | -1.54609E-07 | 5.34939E-09 | -2.82301E-11 |
| 28 | 0 | 1.35785E-05 | -5.77007E-07 | 1.67623E-09 | 0 |
| 29 | 0 | 7.29605E-06 | -4.74389E-07 | 2.46966E-09 | -4.09694E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.67 | mm | 0.0347 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 45.1 | mm | 0.18 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.07 | mm | 0.0323 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.14 | mm | 0.065 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf_1` (calculated 8.71333): BF 8.67 is the printed air distance
  (7.06+1/1.544+0.97=8.68); the paraxial focus of the table's data is 8.71.
