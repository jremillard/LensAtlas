# Zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.64 to 5.83

- lens: US9602733B2/example-13
- source: US9602733B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.64 to 5.83
- half_field_deg: 41.63 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.64 to 5.83, with a half field of 41.63 to 14.95 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.635 | 17.37 | 4.5 | 4 |
| 2 | 24.24 | 4.45 | 24.13 | 6.14 | 9.23 | 5.5 |
| 3 | 40.95 | 5.83 | 14.945 | 0.6 | 13.08 | 14.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.889 | 0.8 | 1.883 / 40.76 | element 1 |
| 2 | 13.101 | 3.5 | air |  |
| 3 | -76.255 | 0.5 | 1.854 / 40.39 | element 2, asphere |
| 4 | 37.934 | 0.2 | air | asphere |
| 5 | 15.214 | 1.5 | 1.94595 / 17.98 | element 3 |
| 6 | 26.122 | d6 | air |  |
| 7 | 8.154 | 2.4 | 1.76802 / 49.24 | element 4, asphere |
| 8 | 11.279 | 0.6 | 1.8081 / 22.76 | element 5 |
| 9 | 8.606 | 2 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 14.609 | 0.4 | 1.8081 / 22.76 | element 6 |
| 12 | 8.383 | 2.7 | 1.76802 / 49.24 | element 7 |
| 13 | -69.528 | d13 | air | asphere |
| 14 | 36.433 | 0.4 | 1.58313 / 59.38 | element 8 |
| 15 | 12.312 | d15 | air | asphere |
| 16 | -25.221 | 2.8 | 1.76802 / 49.24 | element 9 |
| 17 | -16.102 | 12 | air | asphere |
| 18 | infinity | 3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.07603E-05 | 8.22641E-07 | -3.03419E-09 |
| 4 | 0 | 3.78781E-05 | 9.17467E-07 | -1.04299E-09 |
| 7 | 0 | -6.25297E-05 | -3.77391E-07 | -1.26726E-08 |
| 13 | 0 | 1.31616E-04 | 1.24879E-06 | 3.14782E-08 |
| 15 | 0 | 7.80282E-05 | -1.17984E-06 | 0 |
| 17 | 0 | -1.75007E-06 | 5.75761E-09 | -3.96356E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.635 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
