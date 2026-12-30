# Camera lens, 9 elements, 1 mm, f/2.1

- lens: US3958864A/example-18
- source: US3958864A
- example: Example 18 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements and one aspheric surface. The focal length is 1 mm at f/2.1, with
a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0916 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3064 | 0.07701 | 1.713 | element 1 |
| 2 | 0.9426 | 0.49715 | air |  |
| 3 | -3.4587 | 0.78358 | 1.713 | element 2 |
| 4 | -2.2496 | 0.21166 | air |  |
| 5 | 0.9193 | 0.0881 | 1.788 | element 3 |
| 6 | 0.665 | 0.3294 | air |  |
| 7 | 1.219 | 0.3184 | 1.744 | element 4 |
| 8 | -0.846 | 0.4871 | 1.534 | element 5 |
| 9 | 7.7566 | 0.1832 | air |  |
| 10 | -1.275 | 0.108 | 1.945 | element 6 |
| 11 | 3.255 | 0.16275 | 1.714 | element 7 |
| 12 | 2.8504 | 0.03215 | air |  |
| 13 | 9.575 | 0.1221 | 1.788 | element 8, asphere |
| 14 | -1.395 | 0.00215 | air |  |
| 15 | -11.579 | 0.13515 | 1.788 | element 9 |
| 16 | -1.241121 | 1.3448 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 13 | -1 | -1.360417E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 18 in text.md |
| bf | paraxial focus from the last surface |  | 1.3448 | mm | 0.006 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 13; the text gives the coefficients of the front surface of this lens in a table
  of its own, behind the lens tables. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1
  is the reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and
  A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
