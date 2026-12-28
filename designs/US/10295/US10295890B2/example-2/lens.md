# Zoom lens, 18 elements, 22.77 to 39.97 mm, f/2.1 to 2.4

- lens: US10295890B2/example-2
- source: US10295890B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.77 to 39.97
- f_number: 2.1 to 2.4
- half_field_deg: 30.6 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image projection apparatus". It
has 18 elements and 2 aspheric surfaces. The focal length is 22.77 to 39.97 mm at f/2.1 to 2.4, with
a half field of 30.6 to 18.7 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d12 | d15 | d17 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.77 | 2.1 | 30.6 | 32.15 | 2.53 | 4.77 | 43.25 | 2 | 6.92 |
| 2 | 39.97 | 2.4 | 18.7 | 8.34 | 19.45 | 13.36 | 5.8 | 15.15 | 29.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.02 | 3 | 1.516 / 64.1 | element 1, asphere |
| 2 | 55.77 | 10.3 | air |  |
| 3 | 45.37 | 3 | 1.773 / 49.6 | element 2, asphere |
| 4 | 32.88 | 12.15 | air |  |
| 5 | -319.16 | 2.1 | 1.497 / 81.5 | element 3 |
| 6 | 65.97 | 10.31 | air |  |
| 7 | -47.03 | 2.28 | 1.497 / 81.5 | element 4 |
| 8 | 275.87 | 2 | air |  |
| 9 | 175.41 | 8.16 | 1.694 / 50.8 | element 5 |
| 10 | -72.12 | d10 | air |  |
| 11 | 94.46 | 5.55 | 1.678 / 55.3 | element 6 |
| 12 | -148.49 | d12 | air |  |
| 13 | 54.66 | 6.07 | 1.717 / 29.5 | element 7 |
| 14 | -173.05 | 1.85 | 1.805 / 25.5 | element 8 |
| 15 | 117.44 | d15 | air |  |
| 16 | -526.52 | 1.6 | 1.717 / 47.9 | element 9 |
| 17 | 49.97 | d17 | air |  |
| 18 | infinity | 6.64 | air | stop |
| 19 | -38.83 | 1.6 | 1.606 / 43.7 | element 10 |
| 20 | -542.98 | 0.75 | air |  |
| 21 | 104.57 | 5.21 | 1.808 / 22.8 | element 11 |
| 22 | -63 | 4.53 | air |  |
| 23 | -198.98 | 1.8 | 1.855 / 24.8 | element 12 |
| 24 | 57.28 | 7 | 1.516 / 64.1 | element 13 |
| 25 | -62.74 | 1 | air |  |
| 26 | 802.63 | 8.31 | 1.607 / 56.8 | element 14 |
| 27 | -30.76 | 1.9 | 1.855 / 24.8 | element 15 |
| 28 | -114.89 | d28 | air |  |
| 29 | 146 | 7.93 | 1.439 / 94.7 | element 16 |
| 30 | -51.65 | 2.23 | air |  |
| 31 | -48.32 | 2.1 | 1.673 / 38.2 | element 17 |
| 32 | -68.84 | d32 | air |  |
| 33 | 71.08 | 4.85 | 1.946 / 18 | element 18 |
| 34 | 164.91 | 4.5 | air |  |
| 35 | infinity | 38.7 | 1.516 / 64 |  |
| 36 | infinity | 19.5 | 1.841 / 25 |  |
| 37 | infinity | 9.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.01208E-06 | -3.99825E-09 | 5.43485E-12 | -6.44043E-15 | 5.55687E-18 | -2.76239E-21 | 5.91806E-25 |
| 3 | 0 | -3.51212E-06 | 7.77602E-10 | -6.43592E-13 | -1.42976E-16 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.77 | mm | 0.0911 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 72.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 39.97 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 72.5 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop, object distance.
- **Doubtful value** `bf_2` (calculated 72.1449): BF 72.5 is the fixed table distance d34-d37 at the
  2050 mm projection distance; the first reading computes it for infinity.
