# Zoom lens, 15 elements, 7.3 to 48.7 mm, f/2.9 to 5

- lens: US7199940B2/example-5
- source: US7199940B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.3 to 48.7
- f_number: 2.9 to 5
- half_field_deg: 38.1 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 2
aspheric surfaces. The focal length is 7.3 to 48.7 mm at f/2.9 to 5, with a half field of 38.1 to
6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d24 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.3 | 2.9 | 38.1 | 2.2068 | 21.2565 | 4.4227 | 5.4752 | 4.5105 | 0.999637 |
| 2 | 24 | 4 | 12.65 | 19.9136 | 6.7047 | 2.0462 | 16.2164 | 6.763 | 0.999389 |
| 3 | 48.7 | 5 | 6.35 | 28.5702 | 2.4 | 1.699 | 27.1884 | 5.5814 | 0.999051 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.7733 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 44.6048 | 6 | 1.62041 / 60.29 | element 2 |
| 3 | 502.6841 | 0.1 | air |  |
| 4 | 39.2284 | 4.55 | 1.497 / 81.61 | element 3 |
| 5 | 179.0209 | d5 | air |  |
| 6 | 231.9477 | 2.25 | 1.79668 / 45.37 | element 4 |
| 7 | 8.1352 | 6.4 | air | asphere |
| 8 | -24.3449 | 0.9 | 1.62041 / 60.29 | element 5 |
| 9 | 19.8092 | 0.1 | air |  |
| 10 | 16.7821 | 3.4 | 1.84666 / 23.78 | element 6 |
| 11 | -112.6407 | 0.9 | 1.6779 / 55.34 | element 7 |
| 12 | 129.3558 | d12 | air |  |
| 13 | 45.0022 | 0.9 | 1.801 / 34.96 | element 8 |
| 14 | 22.0792 | 2.5 | 1.49782 / 82.52 | element 9 |
| 15 | -27.9147 | 1.2 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 11.635 | 3.7 | 1.60738 / 56.82 | element 10 |
| 18 | -11.2356 | 1.6 | 1.717 / 47.93 | element 11 |
| 19 | 19.118 | d19 | air |  |
| 20 | 42.2272 | 3.5 | 1.6779 / 54.89 | element 12, asphere |
| 21 | -13.6179 | 0.1 | air |  |
| 22 | 104.8201 | 2.6 | 1.48749 / 70.24 | element 13 |
| 23 | -18.201 | 1 | 1.801 / 34.96 | element 14 |
| 24 | 23.5017 | d24 | air |  |
| 25 | 16.0661 | 2.5 | 1.48749 / 70.24 | element 15 |
| 26 | 53.8612 | d26 | air |  |
| 27 | infinity | 1.72 | 1.5168 / 64.2 |  |
| 28 | infinity | 1.441 | air |  |
| 29 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.17 | -1.1807E-05 | -2.8221E-07 | 9.6728E-10 | -3.6526E-11 |
| 20 | 0 | -1.605E-04 | -4.498E-07 | 1.2616E-08 | -3.1336E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
