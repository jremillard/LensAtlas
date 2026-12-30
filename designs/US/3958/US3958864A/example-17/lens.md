# Camera lens, 10 elements, 1 mm, f/2.1

- lens: US3958864A/example-17
- source: US3958864A
- example: Example 17 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 10 elements and one aspheric surface. The focal length is 1 mm at f/2.1, with
a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.08527 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5188 | 0.08471 | 1.713 | element 1 |
| 2 | 0.9116 | 0.47714 | air |  |
| 3 | -3.1396 | 0.49928 | 1.717 | element 2 |
| 4 | -2.1185 | 0.1726 | air |  |
| 5 | 0.8843 | 0.0701 | 1.788 | element 3 |
| 6 | 0.6547 | 0.32675 | air |  |
| 7 | 1.0664 | 0.31445 | 1.744 | element 4 |
| 8 | -0.8614 | 0.06994 | 1.58 | element 5 |
| 9 | 12.362 | 0.07663 | air |  |
| 10 | -6.894 | 0.10818 | 1.57 | element 6 |
| 11 | -1.9554 | 0.17054 | air |  |
| 12 | -0.9923 | 0.22051 | 1.733 | element 7 |
| 13 | -1.0094 | 0.05405 | 1.823 | element 8 |
| 14 | 2.1121 | 0.05038 | air |  |
| 15 | 26.881 | 0.10941 | 1.788 | element 9, asphere |
| 16 | -1.2075 | 0.00191 | air |  |
| 17 | -3.006 | 0.10319 | 1.788 | element 10 |
| 18 | -1.061803 | 1.3448 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 15 | -1 | -1.645779E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 17 in text.md |
| bf | paraxial focus from the last surface |  | 1.3448 | mm | 0.006 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius R4b' (surface 9) is printed as 12.562 in the description and 12.362 in claim 19. With
  12.362 the focal length is 1.00000 and the image distance 1.3448, both as printed; with 12.562
  they are 0.9993 and 1.3430.
- Asphere: surface 15; the text gives the coefficients of the front surface of this lens in a table
  of its own, behind the lens tables. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1
  is the reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and
  A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
