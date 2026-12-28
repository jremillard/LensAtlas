# Zoom lens, 6 elements, 6.47 to 24.86 mm, f/2.74 to 6.14

- lens: US8477230B2/example-1
- source: US8477230B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.47 to 24.86
- f_number: 2.74 to 6.14
- half_field_deg: 35.73 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 6 elements and 6 aspheric surfaces. The focal length
is 6.47 to 24.86 mm at f/2.74 to 6.14, with a half field of 35.73 to 8.6 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.47 | 2.74 | 35.725 | 14.08 | 3.7 | 3.09 |
| 2 | 13.34 | 4.04 | 15.64 | 4.7 | 9.61 | 2.35 |
| 3 | 24.86 | 6.14 | 8.595 | 0.3 | 18.18 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.332 | 0.8 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 12.259 | 0.63 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 23.856 | d3 | air | asphere |
| 4 | 6.08 | 1.46 | 1.7432 / 49.34 | element 3, asphere |
| 5 | -26.523 | 0.1 | air | asphere |
| 6 | infinity | 0.1 | air | stop |
| 7 | 12.2 | 1.23 | 1.8061 / 40.92 | element 4 |
| 8 | -8.871 | 1.03 | 1.72151 / 29.23 | element 5 |
| 9 | 3.944 | d9 | air |  |
| 10 | -20 | 1.78 | 1.52542 / 55.78 | element 6 |
| 11 | -5.926 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.52542 / 55.78 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.145 | 7.25318E-05 | -1.19008E-06 | 2.62337E-08 | 0 |
| 2 | 0 | 1.64212E-05 | -1.18005E-05 | 1.2201E-08 | 0 |
| 3 | -0.228 | -4.45014E-05 | -4.06624E-06 | 7.00304E-08 | 5.4674E-11 |
| 4 | -0.097 | -4.58138E-04 | -3.07424E-05 | 2.28084E-06 | -5.62682E-08 |
| 5 | -3.283 | 4.32944E-04 | -3.85171E-05 | 4.06296E-06 | -1.40317E-07 |
| 11 | -0.852 | 1.04307E-03 | -4.91126E-05 | 1.52891E-06 | -2.22105E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.47 | mm | 0.0259 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.34 | mm | 0.0534 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.86 | mm | 0.0994 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
