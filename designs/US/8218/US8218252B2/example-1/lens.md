# Projection lens, 7 elements, 19.5039 mm

- lens: US8218252B2/example-1
- source: US8218252B2
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.5039
- half_field_deg: 20.415
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Young Optics from the patent "Projection lens". It has 7 elements with 4
aspheric surfaces. The focal length is 19.5039 mm, with a half field of 20.415 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 20.415 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.687284 | 6.184 | 1.801 / 34.967 |  |
| 2 | 85.115112 | 2.049 | air |  |
| 3 | -200.564989 | 0.85 | 1.548 / 45.784 |  |
| 4 | 7.621756 | 5.264 | air |  |
| 5 | infinity | 1.093 | air | stop |
| 6 | -11.617984 | 1.716 | 1.762 / 26.518 |  |
| 7 | 15.162842 | 5.102 | 1.772 / 49.598 |  |
| 8 | -15.807298 | 0.222 | air |  |
| 9 | 22.212781 | 6 | 1.772 / 49.598 |  |
| 10 | -29.263385 | 3.269 | air |  |
| 11 | -25.376039 | 0.982 | 1.531 / 56.044 | asphere |
| 12 | -25.150658 | 1.2 | air | asphere |
| 13 | infinity | 17.5 | 1.517 / 64.167 | plane plate |
| 14 | infinity | 0.15 | air |  |
| 15 | 15.676727 | 2.266 | 1.492 / 57.327 | asphere |
| 16 | 19.526936 | 0.821 | air | asphere |
| 17 | infinity | 0.7 | 1.517 / 64.167 | plane plate |
| 18 | infinity | -0.3489521 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | -0.421482 | -3.4E-04 | 1.39E-06 | 1.34E-07 | -2.26E-09 | 1.58E-11 | -5.02E-14 | 0 |
| 12 | 0.87712 | -2.94E-04 | 2.14E-06 | 1.17E-07 | -2.09E-09 | 1.72E-11 | -6.77E-14 | 0 |
| 15 | -0.106967 | -3.87E-04 | -4.7E-06 | 5E-08 | 1.71E-09 | -1.67E-10 | 4.28E-12 | -3.64E-14 |
| 16 | 0 | -2.1E-04 | -1.3E-05 | 1.81E-07 | -2.69E-09 | 3.71E-11 | 4.87E-13 | -1.17E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.5039 | mm | 0.078 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a field of view of 40.83 degrees. It is taken as the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
