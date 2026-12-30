# Zoom lens, 3 elements, 4 to 10 mm

- lens: US6362925B1/example-1
- source: US6362925B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 10
- f_number: not given
- half_field_deg: 28 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Lens group zoom lens system, and display
device having phototaking function". It has 3 elements and one aspheric surface. The focal length is
4 to 10 mm, with a half field of 28 to 11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 |
|---|---|---|---|---|---|---|
| 1 | 4 | not given | 28 | 1 | 19.962 | 4.828039 |
| 2 | 6.3 | not given | 17.6 | 9.9975 | 10.9007 | 4.89188 |
| 3 | 10 | not given | 11.1 | 18.562 | 2.4 | 4.828041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1212 | 2.8 | 1.51633 / 64.14 | element 1 |
| 2 | 254.4161 | d2 | air |  |
| 3 | 93.5599 | 0.8 | 1.51633 / 64.14 | element 2 |
| 4 | 8.6471 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.7201 | 4.6098 | 1.52542 / 55.78 | element 3 |
| 7 | -4.5588 | d7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | 1.8752E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.828 | mm | 0.0193 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 6.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.8919 | mm | 0.0196 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.828 | mm | 0.0193 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
