# Zoom lens, 13 elements, 68 to 36 mm, f/2.83

- lens: US5000550A/example-9
- source: US5000550A
- example: Example 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68 to 36
- f_number: 2.83
- half_field_deg: 17.5 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 13 elements and one aspheric surface. The focal length is 68 to 36 mm at f/2.83, with
a half field of 17.5 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 68 | 2.828 | 17.5 | 0.95 | 15.77 | 3.31 | 61.358428 |
| 2 | 52.13 | 2.828 | not given | 13.6 | 9.45 | 9.63 | 56.085423 |
| 3 | 36 | 2.828 | 31 | 38.35 | 3.13 | 15.95 | 50.801671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.925 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 39.437 | 5.06 | air |  |
| 3 | 161.711 | 1.77 | 1.68893 / 31.1 | element 2 |
| 4 | 207.985 | 11.03 | air |  |
| 5 | -161.921 | 1.8 | 1.883 / 40.8 | element 3 |
| 6 | 66.611 | 3.86 | 1.84666 / 23.9 | element 4 |
| 7 | -1691.055 | d7 | air |  |
| 8 | 112.777 | 1.5 | 1.84666 / 23.9 | element 5 |
| 9 | 35.015 | 6.53 | 1.71299 / 53.8 | element 6 |
| 10 | -280.715 | 0.15 | air |  |
| 11 | 51.522 | 4.69 | 1.804 / 46.6 | element 7 |
| 12 | 1994.281 | 0.15 | air |  |
| 13 | 55.337 | 3.37 | 1.6968 / 55.5 | element 8 |
| 14 | 221.748 | d14 | air |  |
| 15 | -152.245 | 3.89 | 1.78472 / 25.7 | element 9 |
| 16 | -33.078 | 1.19 | 1.6968 / 55.5 | element 10 |
| 17 | 52.916 | 2.67 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -65.477 | 1.72 | 1.84666 / 23.9 | element 11 |
| 20 | 54.8 | 2.14 | air |  |
| 21 | 3663.553 | 3.14 | 1.6968 / 55.5 | element 12 |
| 22 | -45.021 | 0.15 | air |  |
| 23 | 80.834 | 4.31 | 1.71299 / 53.8 | element 13 |
| 24 | -74.396 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.9E-07 | -1.37E-09 | 3.33E-12 | -2.68E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68 | mm | 0.272 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 52.13 | mm | 0.209 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
