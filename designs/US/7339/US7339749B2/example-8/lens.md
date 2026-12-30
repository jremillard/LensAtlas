# Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.69 to 5

- lens: US7339749B2/example-8
- source: US7339749B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.59
- f_number: 2.69 to 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 5 aspheric surfaces. The focal length is 6.45 to
18.59 mm at f/2.69 to 5. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.45 | 2.69 | not given | 14.08 | 5.56 | 1.94 |
| 2 | 11 | 3.55 | not given | 6.77 | 10.33 | 1.65 |
| 3 | 18.59 | 5 | not given | 2.59 | 17.91 | 1.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.387 | 0.8 | 1.83481 / 42.71 | element 1 |
| 2 | 6.6 | 1.9 | air |  |
| 3 | 18.65 | 2.25 | 2.0017 / 20.65 | element 2, asphere |
| 4 | 49.64 | d4 | air | asphere |
| 5 | infinity | 0.52 | air | stop |
| 6 | 12.288 | 2.1 | 1.58913 / 61.24 | element 3, asphere |
| 7 | -12.431 | 0.1 | air | asphere |
| 8 | 4.7 | 2 | 1.60311 / 60.64 | element 4 |
| 9 | 7.433 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | 3.471 | d10 | air |  |
| 11 | 590.423 | 2.2 | 1.52542 / 55.78 | element 6 |
| 12 | -9.819 | d12 | air | asphere |
| 13 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -17.705 | -7.27267E-05 | -8.24112E-06 | 7.9439E-08 | 8.8809E-10 | -3.41244E-10 |
| 4 | 2.651 | -6.44514E-04 | 1.98569E-06 | -2.56686E-07 | 1.44795E-08 | -3.41244E-10 |
| 6 | 2.651 | -4.50048E-04 | -8.11323E-05 | 2.5001E-06 | -8.39908E-10 | 0 |
| 7 | 9.035 | 7.4629E-04 | -7.81287E-05 | 5.71733E-06 | -8.39908E-10 | 0 |
| 12 | 0 | 3.35417E-04 | -7.88925E-06 | 2.0034E-07 | -8.39908E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 18.59 | mm | 0.0744 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
