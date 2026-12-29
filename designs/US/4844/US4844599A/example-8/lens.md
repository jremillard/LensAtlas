# Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6

- lens: US4844599A/example-8
- source: US4844599A
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 68
- f_number: 2.8 to 3.6
- half_field_deg: 32 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact and high-speed
wide-angle zoom lens system". It has 10 elements and one aspheric surface. The focal length is 36.2
to 68 mm at f/2.8 to 3.6, with a half field of 32 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.8 | 32 | 40.44 | 1.1 | 37.789251 |
| 2 | 50 | 3.2 | 23.4 | 17.75 | 8.54 | 37.782936 |
| 3 | 68 | 3.6 | 17.4 | 2 | 18.24 | 37.774834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.151 | 2 | 1.79952 / 42.2 | element 1 |
| 2 | 25.366 | 7.14 | air |  |
| 3 | 129.09 | 1.9 | 1.7725 / 49.6 | element 2 |
| 4 | 92.893 | 0.1 | air |  |
| 5 | 38.489 | 4.65 | 1.80518 / 25.4 | element 3 |
| 6 | 83.341 | 0.2 | 1.58921 / 41.1 | element 4 |
| 7 | 83.341 | d7 | air | asphere |
| 8 | 33.808 | 3.93 | 1.7725 / 49.6 | element 5 |
| 9 | -401.33 | 2.7 | air |  |
| 10 | 26.422 | 3.46 | 1.7725 / 49.6 | element 6 |
| 11 | 125.719 | 0.87 | air |  |
| 12 | -150.833 | 7 | 1.80518 / 25.4 | element 7 |
| 13 | 18.279 | 4.11 | air |  |
| 14 | 309.005 | 2.59 | 1.58144 / 40.7 | element 8 |
| 15 | -35.631 | d15 | air |  |
| 16 | -131.276 | 1.81 | 1.71736 / 29.5 | element 9 |
| 17 | -69.939 | 0.5 | air |  |
| 18 | -48.221 | 1.5 | 1.6968 / 55.5 | element 10 |
| 19 | -81.622 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.5414E-06 | -3.9349E-09 | -1.8128E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.8 | mm | 0.151 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.8 | mm | 0.151 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.8 | mm | 0.151 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group, in front of surface
  16, and moves on its own when zooming. Its place is not printed.
