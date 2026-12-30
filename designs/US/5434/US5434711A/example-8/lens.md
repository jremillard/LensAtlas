# Zoom lens, 5 elements, 39.19 to 102 mm, f/4 to 8.3

- lens: US5434711A/example-8
- source: US5434711A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.19 to 102
- f_number: 4 to 8.3
- half_field_deg: 29.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 39.19 to 102 mm at f/4 to 8.3, with a half
field of 29.4 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 39.19 | 4 | 29.4 | 4.02 | 14.08 | 12.623077 |
| 2 | 70.2 | 6 | 17.2 | 9.86 | 8.22 | 34.013498 |
| 3 | 102 | 8.3 | 12 | 12.55 | 5.53 | 55.42689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.743 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 86.164 | 2.4 | air | asphere |
| 3 | 14.695 | 4.27 | 1.48749 / 70.2 | element 2 |
| 4 | 165.302 | d4 | air |  |
| 5 | -19.702 | 1.5 | 1.744 / 44.8 | element 3, asphere |
| 6 | 485.91 | 5.4 | 1.56883 / 56.3 | element 4 |
| 7 | -9.399 | d7 | air | asphere |
| 8 | -11.193 | 1.5 | 1.72916 / 54.7 | element 5, asphere |
| 9 | -53.182 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.16051E-06 | -2.76735E-08 | 6.20461E-10 |
| 2 | 0 | 1.51644E-05 | -3.1647E-08 | 9.0435E-10 |
| 5 | 0 | -2.37346E-04 | -1.96777E-06 | -4.43798E-08 |
| 7 | 0 | -5.351E-06 | -5.1536E-08 | 4.84101E-09 |
| 8 | 0 | 7.03969E-05 | 1.37935E-06 | -3.92132E-09 |
| 9 | 0 | -2.51051E-06 | 2.90215E-07 | -1.64928E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.19 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 70.2 | mm | 0.281 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.62 | mm | 0.0505 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.9 | mm | 0.136 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.4 | mm | 0.222 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints d7 = 7.22 and 4.53 for the second and third position. Both are 1.00 too small:
  with the values here the printed focal lengths and back focus follow, and the first and third lens
  group stay at the same distance, as at the first position. With the printed values the focal
  lengths come out 8 to 25 percent too long. Examples 4 to 9 of the patent have the same mistake.
