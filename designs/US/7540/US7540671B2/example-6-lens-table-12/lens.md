# Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.4

- lens: US7540671B2/example-6-lens-table-12
- source: US7540671B2
- example: Example 6 lens table 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 9
- f_number: 2.8 to 5.4
- half_field_deg: 43.9 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 5 aspheric surfaces. The focal length is 3 to 9 mm at
f/2.8 to 5.4, with a half field of 43.9 to 15.8 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 2.8 | 43.9 | 7.57 | 0.37 | 1.44 | 1.96 | 0.710965 |
| 2 | 5.2 | 3.3 | 25.8 | 1.59 | 0.66 | 1.79 | 3.15 | 0.713311 |
| 3 | 9 | 5.4 | 15.8 | 0.74 | 3.8 | 6.68 | 0.1 | 0.708963 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.51633 / 64.14 | element 1 |
| 2 | 2.95 | 2.52 | air | asphere |
| 3 | 5.433 | 0.8 | 1.84666 / 23.78 | element 2 |
| 4 | 6.933 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.215 | 0.81 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -88.64 | 0.1 | air |  |
| 8 | 5.867 | 0.74 | 1.788 / 47.37 | element 4, asphere |
| 9 | -8.024 | 0.6 | 1.68893 / 31.07 | element 5 |
| 10 | 2.566 | d10 | air |  |
| 11 | 7.991 | 0.6 | 1.497 / 81.54 | element 6 |
| 12 | 27.21 | d12 | air | asphere |
| 13 | -29.417 | 0.99 | 1.497 / 81.54 | element 7 |
| 14 | -5.069 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.893 | 1.45261E-03 | 1.41038E-04 | -7.01509E-06 | 4.11221E-07 |
| 6 | 0.128 | 1.53677E-05 | -8.68099E-05 | 2.50336E-04 | -3.99233E-05 |
| 8 | -2.777 | -2.28635E-03 | -5.33394E-04 | -1.51884E-04 | 0 |
| 12 | 0 | 2.30056E-03 | -1.45665E-04 | 2.87717E-05 | 0 |
| 14 | -2.859 | -1.27245E-04 | -4.60322E-05 | -3.26441E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | lens table of Example 6 lens table 12 in text.md |
| f_2 | focal length | position 2 | 5.2 | mm | 0.051 | printed | lens table of Example 6 lens table 12 in text.md |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | lens table of Example 6 lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
