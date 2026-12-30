# Camera lens, 8 elements, 1 mm, f/2

- lens: US3958864A/example-19
- source: US3958864A
- example: Example 19 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements and one aspheric surface. The focal length is 1 mm at f/2, with a
half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0731 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2 | 0.07105 | 1.713 | element 1 |
| 2 | 0.871 | 0.4668 | air |  |
| 3 | -3.496 | 0.56105 | 1.736 | element 2 |
| 4 | -2.2585 | 0.1048 | air |  |
| 5 | 0.8707 | 0.0638 | 1.7883 | element 3 |
| 6 | 0.6334 | 0.3235 | air |  |
| 7 | 1.1119 | 0.29585 | 1.744 | element 4 |
| 8 | -0.8265 | 0.39045 | 1.5403 | element 5 |
| 9 | 16.158 | 0.1462 | air |  |
| 10 | -1.1119 | 0.2413 | 1.905 | element 6 |
| 11 | 2.4908 | 0.034 | air |  |
| 12 | 25.097 | 0.1032 | 1.7883 | element 7, asphere |
| 13 | -1.1825 | 0.002 | air |  |
| 14 | -7.071 | 0.11455 | 1.7883 | element 8 |
| 15 | -1.1209 | 1.3448 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 12 | -1 | -1.428147E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 19 in text.md |
| bf | paraxial focus from the last surface |  | 1.3448 | mm | 0.006 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 12; the text gives the coefficients of the front surface of this lens in a table
  of its own, behind the lens tables. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1
  is the reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and
  A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
