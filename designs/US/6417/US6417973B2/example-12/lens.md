# Zoom lens, 8 elements, 5.1 to 14.7 mm, f/2.563 to 4.555

- lens: US6417973B2/example-12
- source: US6417973B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.7
- f_number: 2.563 to 4.555
- half_field_deg: 28.9 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 2 aspheric surfaces. The focal length is 5.1 to 14.7 mm at f/2.563 to 4.555, with a
half field of 28.9 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.10002 | 2.5634 | 28.9 | 13.85112 | 1.8857 | 1.78523 | 0.95966 |
| 2 | 8.69938 | 3.352 | 18 | 6.66139 | 6.75477 | 1.24854 | 0.959669 |
| 3 | 14.699 | 4.5553 | 10.9 | 2 | 13.41891 | 1.12626 | 0.958164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.2152 | 2.1 | 1.834 / 37.16 | element 1 |
| 2 | 157.3993 | 0.2 | air |  |
| 3 | 34.3744 | 0.7 | 1.7859 / 44.2 | element 2 |
| 4 | 6 | 2.6 | air |  |
| 5 | infinity | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 20.7013 | 0.2 | air |  |
| 7 | 8.1749 | 1.78 | 1.84666 / 23.78 | element 4 |
| 8 | 13.6341 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 4.3541 | 2.75 | 1.8061 / 40.92 | element 5, asphere |
| 11 | -50 | 0.7 | 1.78472 / 25.68 | element 6 |
| 12 | 3.2481 | 0.955 | air |  |
| 13 | 4.5965 | 1.7 | 1.6935 / 53.21 | element 7 |
| 14 | 12.3613 | d14 | air | asphere |
| 15 | 30.1243 | 2.1 | 1.72916 / 54.68 | element 8 |
| 16 | -17.4688 | d16 | air |  |
| 17 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.898E-04 | -1.1989E-05 | -2.0218E-06 |
| 14 | 0 | 1.8641E-03 | 6.5713E-05 | -1.7732E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.10002 | mm | 0.0204 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.96 | mm | 0.006 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 8.69938 | mm | 0.0348 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.96 | mm | 0.006 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 14.699 | mm | 0.0588 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.96 | mm | 0.00735 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
