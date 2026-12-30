# Zoom lens, 5 elements, 6.15 to 23.04 mm, f/2.94 to 5.83

- lens: US7679838B2/example-5
- source: US7679838B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 23.04
- f_number: 2.94 to 5.83
- half_field_deg: 30 to 8.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus including the
same". It has 5 elements and 5 aspheric surfaces. The focal length is 6.15 to 23.04 mm at f/2.94 to
5.83, with a half field of 30 to 8.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 6.15 | 2.94 | 30 | 12.29 | 7 | 1.23 |
| 2 | 15.12 | 4.44 | 13.21 | 2.55 | 5.9 | 8.32 |
| 3 | 23.04 | 5.83 | 8.76 | 0.4 | 6.81 | 13.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.676 | 0.7 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 8.457 | 0.48 | 1.63267 / 21.8 | element 2 |
| 3 | 16.203 | d3 | air | asphere |
| 4 | 4.185 | 2.25 | 1.7725 / 49.6 | element 3, asphere |
| 5 | -18.301 | 0.15 | air |  |
| 6 | -64.598 | 0.58 | 1.84666 / 23.8 | element 4 |
| 7 | 6.293 | d7 | air | asphere |
| 8 | 8.691 | 1.37 | 1.68893 / 31.1 | element 5, asphere |
| 9 | 12 | d9 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.46 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.41503 | -5.46848E-04 | -3.65969E-06 | 2.40296E-06 | -6.43745E-08 |
| 3 | -47.4441 | 8.88447E-04 | -1.08982E-04 | 8.84567E-06 | -2.15931E-07 |
| 4 | -0.132444 | 3.53655E-04 | -4.40118E-06 | 1.48538E-06 | -2.92524E-07 |
| 7 | 0.614058 | 4.14284E-03 | 3.8265E-04 | -1.78107E-06 | 6.80456E-06 |
| 8 | 0 | 7.72276E-05 | -5.37428E-06 | 1.4078E-06 | -8.55542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.46 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 15.12 | mm | 0.0605 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49 | mm | 0.00756 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.04 | mm | 0.0922 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.47 | mm | 0.0115 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the vertex and the edge of the front surface of the second lens
  unit. So the front surface of that unit, surface 4, is taken.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 0.480609),
  `bf_3` (calculated 0.458235). The patent means something else, or the number was misread.
