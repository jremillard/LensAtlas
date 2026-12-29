# Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6

- lens: US5035492A/example-5
- source: US5035492A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 68
- f_number: 2.8 to 3.6
- half_field_deg: 31.8 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact and high-speed
wide-angle zoom lens system". It has 10 elements and one aspheric surface. The focal length is 36.2
to 68 mm at f/2.8 to 3.6, with a half field of 31.8 to 17.4 degrees. The table gives 3 positions.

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
| 1 | 36.2 | 2.8 | 31.8 | 40.56 | 1.3 | 36.993222 |
| 2 | 50 | 3.2 | 23.3 | 17.8 | 8.32 | 36.993411 |
| 3 | 68 | 3.6 | 17.4 | 2 | 17.48 | 36.987005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.008 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 25.021 | 8.47 | air |  |
| 3 | 657.128 | 0.2 | 1.58921 / 41.1 | element 2, asphere |
| 4 | 657.128 | 1.9 | 1.7725 / 49.6 | element 3 |
| 5 | 82.683 | 0.1 | air |  |
| 6 | 35.27 | 5.07 | 1.80518 / 25.4 | element 4 |
| 7 | 80.294 | d7 | air |  |
| 8 | 33.498 | 3.91 | 1.7725 / 49.6 | element 5 |
| 9 | -380.69 | 2.7 | air |  |
| 10 | 25.346 | 3.44 | 1.7725 / 49.6 | element 6 |
| 11 | 107.426 | 0.96 | air |  |
| 12 | -171.983 | 6.86 | 1.80518 / 25.4 | element 7 |
| 13 | 17.562 | 4.49 | air |  |
| 14 | 155.604 | 2.61 | 1.58144 / 40.7 | element 8 |
| 15 | -37.313 | d15 | air |  |
| 16 | -98.218 | 1.81 | 1.6727 / 32.1 | element 9 |
| 17 | -55.574 | 1.5 | 1.6968 / 55.5 | element 10 |
| 18 | -135.135 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.0867E-06 | 3.8254E-09 | -7.569E-12 | 1.1202E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37 | mm | 0.148 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37 | mm | 0.148 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group, in front of surface
  16, and moves on its own when zooming. Its place is not printed.
