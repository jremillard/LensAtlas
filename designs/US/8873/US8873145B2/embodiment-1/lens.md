# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8873145B2/embodiment-1
- source: US8873145B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.75 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 9 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.75 to 14.8 degrees. The table gives 3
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
| 1 | 14.4901 | 3.64071 | 40.7465 | 17.0129 | 2.1442 | 6.4901 | 14.198827 |
| 2 | 24.2333 | 5.30497 | 24.2568 | 6.6327 | 6.6384 | 7.1788 | 14.198219 |
| 3 | 40.5299 | 5.82465 | 14.8037 | 0.6 | 13.479 | 9.2741 | 14.197166 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.4228 | 0.8 | 1.854 / 40.4 | element 1 |
| 2 | 8.6988 | 5.3536 | air | asphere |
| 3 | -16.2434 | 0.5 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 21.9019 | 1.252 | 1.94595 / 18 | element 3 |
| 6 | 40.032 | d6 | air |  |
| 7 | 11.8996 | 2.0215 | 1.772 / 50 | element 4, asphere |
| 8 | -1000 | 1 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 25.4738 | 0.5899 | 1.90366 / 31.3 | element 5 |
| 11 | 7.3484 | 2.7095 | 1.497 / 81.6 | element 6 |
| 12 | -33.6811 | 1.5 | air |  |
| 13 | 33.6399 | 1.2 | 1.58144 / 40.9 | element 7 |
| 14 | -86.3438 | d14 | air |  |
| 15 | 89.0119 | 0.4 | 1.772 / 50 | element 8, asphere |
| 16 | 10.6413 | d16 | air | asphere |
| 17 | 43.3275 | 3.1962 | 1.772 / 50 | element 9, asphere |
| 18 | -62.3352 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.04224E-05 | -3.39736E-07 | 0 | 0 |
| 3 | 0 | 8.94998E-05 | -1.77785E-06 | 3.92646E-08 | -3.91376E-10 |
| 4 | 0 | 7.11423E-05 | -1.79171E-06 | 2.824E-08 | -2.93586E-10 |
| 7 | 0 | -4.57043E-05 | -8.52737E-08 | 3.62974E-09 | -1.40385E-09 |
| 8 | 0 | 4.15779E-05 | -2.33061E-07 | -3.9885E-09 | -1.29915E-09 |
| 15 | 0 | 1E-04 | -1.10837E-05 | 2.79906E-07 | -2.65808E-09 |
| 16 | 0 | 1.21515E-04 | -1.15513E-05 | 1.97566E-07 | -9.89769E-10 |
| 17 | 0 | 7.90705E-05 | -1.0313E-06 | 1.21938E-08 | -8.96221E-11 |
| 18 | 0 | 5.7384E-05 | -1.13324E-06 | 1.4322E-08 | -1.00247E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7465 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.2333 | mm | 0.0969 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 40.5299 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
