# Zoom lens, 19 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-59
- source: US9915811B2
- example: Table 59, TABLE-US-00059 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 19 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | not given | 22.758 | 4.9 | 26.474 | 65.854216 |
| 2 | 35 | 4.6 | not given | 14.335 | 8.723 | 15.558 | 74.567258 |
| 3 | 43.87 | 4.6 | not given | 7.301 | 12.368 | 5.816 | 87.306077 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.732 | 2.06 | 1.79952 / 42.2 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 22.431 | 7.59 | air | asphere |
| 4 | 44.393 | 1.65 | 1.816 / 46.6 | element 3 |
| 5 | 25.367 | 13.4 | air |  |
| 6 | -86.316 | 2 | 1.6779 / 55.3 | element 4 |
| 7 | 53.947 | 4.95 | air |  |
| 8 | 55.435 | 7.13 | 1.6398 / 34.5 | element 5 |
| 9 | -149.495 | d9 | air |  |
| 10 | 83.857 | 3.2 | 1.6727 / 32.1 | element 6 |
| 11 | 327.659 | 1.1 | air |  |
| 12 | 69.229 | 2.29 | 1.80518 / 25.4 | element 7 |
| 13 | 28.168 | 7.59 | 1.58144 / 40.7 | element 8 |
| 14 | -184.84 | 5.27 | air |  |
| 15 | 84.318 | 3.78 | 1.497 / 81.6 | element 9 |
| 16 | -141.779 | 1.71 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -187.069 | 1.5 | 1.83481 / 42.7 | element 10 |
| 19 | 34.987 | 4.61 | 1.53172 / 48.9 | element 11 |
| 20 | -76.198 | 0.8 | air |  |
| 21 | -168.6 | 1.5 | 1.83481 / 42.7 | element 12 |
| 22 | 54.034 | 0.97 | air |  |
| 23 | 53.321 | 2.43 | 1.80518 / 25.4 | element 13 |
| 24 | 545.285 | d24 | air |  |
| 25 | 34.169 | 5.59 | 1.8 / 29.9 | element 14 |
| 26 | infinity | 1.5 | 1.801 / 35 | element 15 |
| 27 | 22.167 | 11.18 | 1.497 / 81.6 | element 16 |
| 28 | -70.031 | 0.75 | air |  |
| 29 | -3178.15 | 0.3 | 1.52972 / 42.7 | element 17, asphere |
| 30 | -3178.15 | 2.61 | 1.834 / 37.2 | element 18 |
| 31 | 31.757 | 8.18 | 1.497 / 81.6 | element 19 |
| 32 | -76.901 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.715E-06 | -1.463E-09 | -5.046E-13 | -3.263E-15 |
| 29 | 0 | -2.635E-06 | 3.314E-10 | -1.586E-13 | 2.446E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00059 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.85 | mm | 0.263 | printed | TABLE-US-00059 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00059 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.57 | mm | 0.298 | printed | TABLE-US-00059 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00059 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.31 | mm | 0.349 | printed | TABLE-US-00059 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
