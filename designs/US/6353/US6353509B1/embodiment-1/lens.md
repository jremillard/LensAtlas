# Wide-angle lens, 6 elements, f = 1, f/2, half field 31 degrees

- lens: US6353509B1/embodiment-1
- source: US6353509B1
- example: Embodiment 1, table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 6 elements
and 1 aspheric surface. The focal length is 1 mm at f/2, with a half field of 31 degrees.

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
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2799 | 0.0975 | 1.7725 / 49.6 | element 1 |
| 2 | 0.723 | 0.55441 | air |  |
| 3 | 1.1692 | 0.29379 | 1.83481 / 42.7 | element 2 |
| 4 | -2.3587 | 0.13928 | air |  |
| 5 | infinity | 0.41785 | air | stop |
| 6 | -0.6203 | 0.08357 | 1.84666 / 23.8 | element 3 |
| 7 | 3.0773 | 0.02152 | air |  |
| 8 | 38.5701 | 0.25215 | 1.7725 / 49.6 | element 4 |
| 9 | -0.9432 | 0.02786 | air |  |
| 10 | -7.5568 | 0.25186 | 1.72916 / 54.7 | element 5 |
| 11 | -1.1852 | 0.15757 | air |  |
| 12 | 1.6338 | 0.26926 | 1.49018 / 57.8 | element 6, asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.41785 | 1.51633 / 64.2 | filter or cover glass |
| 15 | infinity | 0.54632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.5783681 | -6.038269E-05 | -3.509827E-09 | -1.522329E-11 | -7.904167E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1, table 1, in text.md |
| bf | paraxial focus from the last surface |  | 0.54632 | mm | 0.006 | printed | Embodiment 1, table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
