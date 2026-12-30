# Camera lens, 13 elements, 1 mm, f/3.5

- lens: US3864026A/example-4
- source: US3864026A
- example: Example 4 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Wide angle photographic lens". It has 13
elements and one aspheric surface. The focal length is 1 mm at f/3.5, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0575 behind surface 19, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.222 | 0.188 | 1.623 / 58.1 | element 1 |
| 2 | 1.723 | 0.788 | air |  |
| 3 | 3.316 | 0.122 | 1.691 / 54.7 | element 2 |
| 4 | 1.592 | 0.706 | air |  |
| 5 | 12.37 | 0.311 | 1.785 / 26.1 | element 3 |
| 6 | -10.26 | 0.061 | air |  |
| 7 | 2.505 | 0.093 | 1.713 / 53.9 | element 4 |
| 8 | 1.32 | 0.502 | air |  |
| 9 | 3.437 | 0.751 | 1.713 / 53.9 | element 5 |
| 10 | -1.32 | 0.263 | 1.548 / 45.8 | element 6 |
| 11 | -3.998 | 0.007 | air |  |
| 12 | 1.349 | 0.047 | 1.788 / 47.4 | element 7 |
| 13 | 0.507 | 0.231 | air |  |
| 14 | 1.76 | 0.383 | 1.785 / 26.1 | element 8 |
| 15 | -6.958 | 0.056 | air |  |
| 16 | infinity | 0.052 | 1.522 / 59.5 | filter |
| 17 | infinity | 0.043 | air |  |
| 18 | -16.74 | 0.176 | 1.465 / 65.7 | element 9 |
| 19 | -0.706 | 0.115 | air |  |
| 20 | -1.339 | 0.469 | 1.785 / 26.1 | element 10 |
| 21 | 2.469 | 0.001 | 1.51 / 59 | element 11 |
| 22 | 2.701 | 0.068 | air | asphere |
| 23 | -3.487 | 0.142 | 1.465 / 65.7 | element 12 |
| 24 | -0.87 | 0.003 | air |  |
| 25 | -4.205 | 0.165 | 1.465 / 65.7 | element 13 |
| 26 | -1.049 | 2.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 22 | -1 | 1.045481E-01 | -3.482251E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 2.334 | mm | 0.009 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 22; the text gives the coefficients behind the lens tables. The sagitta is c_1 H²
  + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the reciprocal of twice the vertex radius. That is a
  parabola with added terms, so K is -1 and A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
