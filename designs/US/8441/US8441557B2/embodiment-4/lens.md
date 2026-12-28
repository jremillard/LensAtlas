# Zoom lens, 14 elements, 2.327 to 63.507 mm, f/1.89 to 3.51

- lens: US8441557B2/embodiment-4
- source: US8441557B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.327 to 63.507
- f_number: 1.89 to 3.51
- half_field_deg: 34.48 to 1.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 14 elements
and 10 aspheric surfaces. The focal length is 2.327 to 63.507 mm at f/1.89 to 3.51, with a half
field of 34.48 to 1.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 2.327 | 1.89 | 34.48 | 0.781 | 20.382 | 5.918 | 2.102 |
| 2 | 12.165 | 2.46 | 6.98 | 13.974 | 7.188 | 2.742 | 5.278 |
| 3 | 63.507 | 3.51 | 1.33 | 20.363 | 0.8 | 5.911 | 2.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.548 | 0.9 | 1.847 / 23.78 | element 1 |
| 2 | 47.982 | 3.537 | 1.593 / 68.62 | element 2 |
| 3 | -52.448 | 0.15 | air |  |
| 4 | 51.14 | 2.191 | 1.697 / 55.46 | element 3 |
| 5 | -163.012 | 0.15 | air |  |
| 6 | 21.502 | 1.83 | 1.883 / 40.81 | element 4 |
| 7 | 43.246 | d7 | air |  |
| 8 | 91.662 | 0.6 | 1.806 / 40.73 | element 5, asphere |
| 9 | 4.794 | 1.821 | air | asphere |
| 10 | -7.092 | 0.4 | 1.883 / 40.81 | element 6 |
| 11 | 9.573 | 1.473 | 1.946 / 17.98 | element 7 |
| 12 | -20.387 | 0.15 | air |  |
| 13 | 18.058 | 0.6 | 1.806 / 40.73 | element 8, asphere |
| 14 | 14.567 | d14 | air | asphere |
| 15 | infinity | 1.1 | air | stop |
| 16 | 14.084 | 2.066 | 1.583 / 59.46 | element 9, asphere |
| 17 | -26.234 | d17 | air | asphere |
| 18 | 10.715 | 1.299 | 1.694 / 53.2 | element 10, asphere |
| 19 | infinity | 0.45 | 1.923 / 20.88 | element 11 |
| 20 | 13.53 | 1.704 | 1.497 / 81.61 | element 12 |
| 21 | -10.069 | d21 | air |  |
| 22 | -27.754 | 1.5 | 1.729 / 54.04 | element 13 |
| 23 | 5.993 | 2.336 | air | asphere |
| 24 | 5.131 | 2.8 | 1.497 / 81.56 | element 14, asphere |
| 25 | -8.011 | 1.2 | air | asphere |
| 26 | infinity | 1.01 | 1.552 / 63.42 |  |
| 27 | infinity | 0.25 | air |  |
| 28 | infinity | 0.5 | 1.517 / 64.2 |  |
| 29 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.94E-04 | -1.41E-04 | 1.38E-05 | -3.94E-07 |
| 9 | 0 | 9.96E-04 | -1.75E-04 | -5.87E-06 | 2.66E-06 |
| 13 | 0 | 1.28E-03 | -4.28E-04 | 1.11E-05 | 1.1E-06 |
| 14 | 0 | 7.96E-04 | -4.09E-04 | 1.49E-05 | 7.23E-07 |
| 16 | 0 | 5.3E-06 | -1.88E-05 | 6.3E-07 | 0 |
| 17 | 0 | 9.46E-05 | -1.72E-05 | 6.47E-07 | 0 |
| 18 | 0 | -3.59E-04 | -6.01E-06 | 1.75E-07 | 0 |
| 23 | 0 | -2.7E-04 | -1.68E-04 | 2.96E-05 | -1.92E-06 |
| 24 | 0 | -1.56E-04 | -3.93E-06 | 6.18E-06 | 5.43E-07 |
| 25 | 0 | 3.1E-03 | 1.51E-04 | -3.1E-05 | 4.49E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.327 | mm | 0.00931 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12.165 | mm | 0.0487 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 63.507 | mm | 0.254 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
