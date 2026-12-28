# Zoom lens, 8 elements, 3.18 to 7.95 mm, f/1.84 to 3.1

- lens: US8824058B2/example-5
- source: US8824058B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.18 to 7.95
- f_number: 1.84 to 3.1
- half_field_deg: 46.72 to 21.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 3.18 to 7.95 mm at f/1.84 to 3.1, with a half
field of 46.72 to 21.59 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.18 | 1.84 | 46.72 | 11.88 | 7.11 | 0 |
| 2 | 7.95 | 3.1 | 21.59 | 3.55 | 0.96 | 6.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.942 | 0.8 | 1.7859 / 44.2 | element 1 |
| 2 | 8.7868 | 2.94 | air |  |
| 3 | -70.8941 | 2.93 | 1.53389 / 56 | element 2, asphere |
| 4 | -26.6446 | 0.37 | air | asphere |
| 5 | 400.8261 | 0.7 | 1.7859 / 44.2 | element 3 |
| 6 | 5.8867 | 2.44 | air |  |
| 7 | 8.1404 | 1.54 | 1.92286 / 18.9 | element 4 |
| 8 | 11.852 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.2098 | 1.5 | 1.53389 / 56 | element 5, asphere |
| 11 | 52.9915 | 0.1 | air | asphere |
| 12 | 9.2969 | 4.14 | 1.497 / 81.5 | element 6 |
| 13 | -11.5666 | 0.87 | air |  |
| 14 | 14.2844 | 0.7 | 1.92286 / 20.9 | element 7 |
| 15 | 5.9671 | 0.95 | air |  |
| 16 | 15.0986 | 2.25 | 1.51742 / 52.4 | element 8 |
| 17 | -16.6844 | d17 | air |  |
| 18 | infinity | 1.01 | 1.51633 / 64.1 |  |
| 19 | infinity | 6.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.15512555E-03 | 4.63209518E-04 | 1.00473917E-04 | -2.62873609E-05 | 1.35555017E-06 | 5.74392491E-09 | -2.60745641E-08 |
| 4 | 0 | -1.94623465E-03 | 2.52796589E-03 | -3.74279507E-04 | -1.43978882E-05 | 4.10668149E-06 | 5.42252724E-07 | 4.15486735E-09 |
| 10 | 0 | 1.92172358E-03 | -1.18082835E-03 | 5.95776768E-04 | -8.55219828E-05 | -4.7207841E-06 | 7.37744871E-07 | 1.82849964E-07 |
| 11 | 0 | 1.98334763E-03 | -3.45009857E-04 | 4.03232975E-04 | -2.20337853E-05 | -9.21699036E-06 | 1.20539081E-06 | -6.65042934E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 5.11033586E-09 | 8.6435518E-10 | -1.4407998E-10 | 0 | 0 | 0 | 0 |
| 4 | -1.45090144E-08 | -1.53424052E-09 | 2.60125627E-10 | 0 | 0 | 0 | 0 |
| 10 | 5.54926203E-09 | -3.93487769E-10 | -2.92839034E-10 | 3.11584436E-11 | -1.47954864E-11 | -2.87211663E-12 | 3.00829759E-13 |
| 11 | 5.97488617E-09 | 3.8200197E-09 | 9.08656714E-11 | -1.56124185E-10 | 2.62156555E-11 | 1.04054388E-12 | -1.03639592E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.18 | mm | 0.0127 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
