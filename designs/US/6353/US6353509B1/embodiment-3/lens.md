# Wide-angle lens, 6 elements, f = 1, f/2.2, half field 31.6 degrees

- lens: US6353509B1/embodiment-3
- source: US6353509B1
- example: Embodiment 3, table 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 6 elements
and 1 aspheric surface. The focal length is 1 mm at f/2.2, with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1056 | 0.09881 | 1.7725 / 49.6 | element 1 |
| 2 | 0.6575 | 0.7311 | air |  |
| 3 | 1.4342 | 0.28021 | 1.83481 / 42.7 | element 2 |
| 4 | -1.9158 | 0.14116 | air |  |
| 5 | infinity | 0.42347 | air | stop |
| 6 | -0.7823 | 0.08469 | 1.84666 / 23.8 | element 3 |
| 7 | 2.3156 | 0.03064 | air |  |
| 8 | infinity | 0.25579 | 1.7725 / 49.6 | element 4 |
| 9 | -1.135 | 0.02823 | air |  |
| 10 | 28.7723 | 0.31221 | 1.713 / 53.9 | element 5 |
| 11 | -1.3856 | 0.19374 | air |  |
| 12 | 1.9088 | 0.27518 | 1.49018 / 57.8 | element 6, asphere |
| 13 | -220.2414 | 0.1 | air |  |
| 14 | infinity | 0.42347 | 1.51633 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.5851025 | -5.497821E-05 | -1.824476E-09 | -3.441003E-13 | -1.582309E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3, table 3, in text.md |
| bf | paraxial focus from the last surface |  | 0.5268 | mm | 0.006 | printed | Embodiment 3, table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
