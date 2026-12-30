# Zoom lens, 15 elements, 20.6 to 34.1 mm, f/2.8

- lens: US5000550A/example-11
- source: US5000550A
- example: Example 11, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34.1
- f_number: 2.8
- half_field_deg: 46.4 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 15 elements and one aspheric surface. The focal length is 20.6 to 34.1 mm at f/2.8,
with a half field of 46.4 to 32.3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.8 | 46.4 | 17.43 | 2.33 | 5.9 | 39.595913 |
| 2 | 27.22 | 2.8 | not given | 7.2 | 4.79 | 3.44 | 44.784058 |
| 3 | 34.1 | 2.8 | 32.3 | 1.16 | 7.31 | 0.92 | 50.126783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.5 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 21.539 | 9.9 | air |  |
| 3 | 1294.013 | 3.2 | 1.60342 / 38 | element 2 |
| 4 | -159.024 | 4.2 | air |  |
| 5 | -67.5 | 1.6 | 1.883 / 40.8 | element 3 |
| 6 | 42.369 | 2.38 | air |  |
| 7 | 51.078 | 3.4 | 1.84666 / 23.9 | element 4 |
| 8 | -498.817 | d8 | air |  |
| 9 | 75.189 | 1.2 | 1.84666 / 23.9 | element 5 |
| 10 | 26.437 | 4.65 | 1.6516 / 58.5 | element 6 |
| 11 | -47.049 | 0.15 | air |  |
| 12 | 26.461 | 3.14 | 1.6516 / 58.5 | element 7 |
| 13 | 118.673 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -61.755 | 1.1 | 1.816 / 46.6 | element 8 |
| 16 | 51.081 | 2.05 | air |  |
| 17 | -35.628 | 1.1 | 1.6968 / 55.5 | element 9 |
| 18 | 28.535 | 4.1 | 1.80518 / 25.4 | element 10 |
| 19 | -53.18 | d19 | air |  |
| 20 | 65.876 | 3 | 1.51633 / 64.1 | element 11 |
| 21 | -104.732 | 0.77 | air |  |
| 22 | 70.547 | 2 | 1.76182 / 26.5 | element 12 |
| 23 | 35.224 | 2.05 | air |  |
| 24 | -11575.391 | 3.8 | 1.6968 / 55.5 | element 13 |
| 25 | -39.033 | 0.2 | air |  |
| 26 | 644.139 | 7.5 | 1.6516 / 58.5 | element 14 |
| 27 | -17.955 | 1.4 | 1.84666 / 23.9 | element 15 |
| 28 | -49.807 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.46544E-06 | -7.56212E-10 | 6.88622E-13 | 2.33118E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 27.22 | mm | 0.109 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 34.1 | mm | 0.136 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space 8 at the middle position is printed as 7.7. 7.2 is used: with it the focal length is
  27.20 (27.22 is printed) and the image distance has grown by 5.19 (5.21 is printed). With 7.7
  they are 26.84 and 4.71.
- The patent prints no focal length for position 2.
