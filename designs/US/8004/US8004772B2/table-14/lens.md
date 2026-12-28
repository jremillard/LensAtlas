# Zoom lens, 8 elements, 5.542 to 26.502 mm, f/2.89 to 6.1

- lens: US8004772B2/table-14
- source: US8004772B2
- example: Table 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.542 to 26.502
- f_number: 2.89 to 6.1
- half_field_deg: 43.79 to 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 5.542 to 26.502 mm at f/2.89 to 6.1,
with a half field of 43.79 to 9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5419 | 2.88513 | 43.7864 | 16.7018 | 2.9482 | 4.6153 | 0.508387 |
| 2 | 12.5134 | 4.73316 | 20.3478 | 5.2335 | 11.5357 | 3.9206 | 0.464364 |
| 3 | 26.5024 | 6.09875 | 9.7989 | 0.2434 | 26.7513 | 3.0982 | 0.505788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.478 | 1.039 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 6.636 | 2.057 | air | asphere |
| 3 | 11.131 | 2.324 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 21.129 | d4 | air |  |
| 5 | 6.034 | 1.851 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 143.527 | 0.201 | air |  |
| 7 | 15.895 | 1.28 | 1.72916 / 54.7 | element 4 |
| 8 | -20.091 | 0.012 | 1.56732 / 42.8 | element 5 |
| 9 | -20.091 | 0.479 | 1.76182 / 26.6 | element 6 |
| 10 | 4.562 | 0.746 | air |  |
| 11 | 24.993 | 1.113 | 1.6968 / 55.5 | element 7 |
| 12 | -26.97 | 0.487 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -141.285 | 1.538 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -14.748 | d15 | air | asphere |
| 16 | infinity | 0.341 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.609 | air |  |
| 18 | infinity | 0.609 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.86219E-06 | 5.09247E-07 | -5.94077E-09 | 1.6457E-12 | 0 | 0 |
| 2 | -1.53666 | 5.02282E-04 | 4.46163E-06 | -9.10715E-07 | 4.91821E-08 | -1.09034E-09 | 8.46522E-12 |
| 3 | 0 | 5.74073E-05 | 3.98544E-06 | -6.026E-07 | 2.93515E-08 | -6.16876E-10 | 4.72214E-12 |
| 5 | 0 | -3.87012E-04 | 1.94856E-06 | -3.17953E-06 | 4.47726E-07 | -3.24123E-08 | 9.30481E-10 |
| 14 | 0 | 2.21186E-04 | -1.82685E-05 | 5.87291E-07 | 7.67561E-09 | -4.19983E-10 | 0 |
| 15 | 0 | 3.95412E-04 | -2.36935E-05 | 8.28888E-07 | 3.84189E-09 | -4.16995E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5419 | mm | 0.0222 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50832 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.7864 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 12.5134 | mm | 0.0501 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4642 | mm | 0.00626 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 26.5024 | mm | 0.106 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50531 | mm | 0.0133 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 4.74045): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
