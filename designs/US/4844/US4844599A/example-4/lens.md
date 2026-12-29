# Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6

- lens: US4844599A/example-4
- source: US4844599A
- example: Example 4, in text.md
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

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.8 | 32 | 37.91 | 1.1 | 36.992013 |
| 2 | 50 | 3.2 | 23.3 | 16.71 | 8.32 | 36.993513 |
| 3 | 68 | 3.6 | 17.4 | 2 | 17.74 | 36.984498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.377 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 25.871 | 8.18 | air |  |
| 3 | 789.315 | 1.9 | 1.7725 / 49.6 | element 2 |
| 4 | 67.202 | 0.1 | air |  |
| 5 | 31.77 | 0.5 | 1.58921 / 41.1 | element 3, asphere |
| 6 | 36.45 | 4.69 | 1.80518 / 25.4 | element 4 |
| 7 | 77.825 | d7 | air |  |
| 8 | 31.031 | 4.03 | 1.7725 / 49.6 | element 5 |
| 9 | -420.942 | 2.7 | air |  |
| 10 | 22.268 | 3.43 | 1.7725 / 49.6 | element 6 |
| 11 | 68.048 | 1.04 | air |  |
| 12 | -328.39 | 5 | 1.80518 / 25.4 | element 7 |
| 13 | 16.156 | 4.27 | air |  |
| 14 | 134.754 | 2.49 | 1.58144 / 40.7 | element 8 |
| 15 | -42.066 | d15 | air |  |
| 16 | -49.53 | 1.92 | 1.6727 / 32.1 | element 9 |
| 17 | -34.444 | 1.5 | 1.6968 / 55.5 | element 10 |
| 18 | -52.939 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.5031E-06 | -3.9697E-11 | 3.3988E-13 | -4.6099E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37 | mm | 0.148 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37 | mm | 0.148 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group, in front of surface
  16, and moves on its own when zooming. Its place is not printed.
