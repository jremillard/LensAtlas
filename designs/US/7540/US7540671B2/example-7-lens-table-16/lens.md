# Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 3.9

- lens: US7540671B2/example-7-lens-table-16
- source: US7540671B2
- example: Example 7 lens table 16, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 13.2
- f_number: 2.8 to 3.9
- half_field_deg: 34.3 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.4 to 13.2 mm at
f/2.8 to 3.9, with a half field of 34.3 to 10.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 34.3 | 0.24 | 4.46 | 2.61 | 0.25 | 3.31 | 0.730568 |
| 2 | 7.6 | 3.4 | 17.9 | 2.31 | 2.39 | 1.19 | 1.54 | 3.45 | 0.709481 |
| 3 | 13.2 | 3.9 | 10.4 | 4.55 | 0.15 | 0.1 | 3.28 | 2.8 | 0.705017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.725 | 1.09 | 1.497 / 81.54 | element 1, asphere |
| 2 | -16.531 | d2 | air |  |
| 3 | -8.82 | 0.6 | 1.816 / 46.62 | element 2, asphere |
| 4 | 4.699 | 0.42 | air |  |
| 5 | 5.723 | 0.74 | 1.84666 / 23.78 | element 3 |
| 6 | 13.62 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 3.02 | 1.71 | 1.72916 / 54.68 | element 4, asphere |
| 9 | -7.65 | 0.1 | air |  |
| 10 | -55.896 | 0.89 | 1.84666 / 23.78 | element 5 |
| 11 | 3.002 | d11 | air | asphere |
| 12 | 5.067 | 0.8 | 1.84666 / 23.78 | element 6, asphere |
| 13 | 12.083 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.66609E-04 | -2.7421E-06 | -1.8573E-07 | 0 |
| 3 | -12.939 | -1.39316E-03 | 9.75592E-05 | -2.56373E-06 | 0 |
| 8 | -0.005 | -3.06313E-03 | -2.32293E-04 | -7.53412E-05 | 3.30742E-06 |
| 11 | -1.189 | 1.28018E-02 | 1.75616E-03 | -7.21525E-05 | 0 |
| 12 | -4.764 | 3.80909E-03 | -1.52897E-04 | 5.78542E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 7 lens table 16 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 7 lens table 16 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | lens table of Example 7 lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Real rays at the wide-angle end do not meet well at the edge of the field; A8 of surface 11 with
  the other sign would be sharper. The printed number is kept.
