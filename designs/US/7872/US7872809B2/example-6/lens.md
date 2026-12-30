# Zoom lens, 6 elements, 5.905 to 11.496 mm, f/3.46 to 4.92

- lens: US7872809B2/example-6
- source: US7872809B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.905 to 11.496
- f_number: 3.46 to 4.92
- half_field_deg: 31.2 to 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical system and imaging system
incorporating it". It has 6 elements and 3 aspheric surfaces. The focal length is 5.905 to 11.496 mm
at f/3.46 to 4.92, with a half field of 31.2 to 16.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.905 | 3.46 | 31.2 | 6.3 | 6.45 | 1.32 |
| 2 | 7.995 | 4.01 | 23.6 | 3.66 | 8.89 | 1.03 |
| 3 | 11.496 | 4.92 | 16.6 | 1.3 | 12.18 | 1.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.182 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 3.312 | 1.4 | air | asphere |
| 3 | 7.062 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 36.331 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.057 | 2.3 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 100 | 0.8 | 1.84666 / 23.78 | element 4 |
| 8 | 6.615 | 2.4 | 1.48749 / 70.23 | element 5 |
| 9 | -13.364 | d9 | air | asphere |
| 10 | 50 | 1.2 | 1.48749 / 70.23 | element 6 |
| 11 | -50 | 0.8 | air |  |
| 12 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.332 | -1.50043E-03 | -1.60862E-04 | 3.25971E-06 | 6.0512E-10 |
| 6 | -1.287 | 1.60279E-03 | 7.70238E-05 | -8.90829E-06 | 8.95272E-07 |
| 9 | 0 | 3.47544E-03 | 4.02997E-04 | 3.07449E-06 | 2.96993E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.905 | mm | 0.0236 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 7.995 | mm | 0.032 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 11.496 | mm | 0.046 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
