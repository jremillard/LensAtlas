# Projection lens, 20 elements, 8.794 mm, f/2.8

- lens: US9784951B2/example-3
- source: US9784951B2
- example: Example 3, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.794
- f_number: 2.8
- half_field_deg: 57.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system utilizing a re-imaging method and
image projection apparatus including the same". It has 20 elements with 4 aspheric surfaces. The
focal length is 8.794 mm at f/2.8, with a half field of 57.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 840 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.972 | 4 | 1.812 / 25.4 |  |
| 2 | 29.724 | 6 | air | asphere |
| 3 | 43.878 | 3.5 | 1.518 / 64.1 | asphere |
| 4 | 11.246 | 29.77 | air | asphere |
| 5 | -105.952 | 2 | 1.854 / 23.8 |  |
| 6 | 25.424 | 3.46 | 1.597 / 67.7 |  |
| 7 | -16.525 | 0.91 | air |  |
| 8 | -12.828 | 2 | 1.854 / 23.8 |  |
| 9 | 54.446 | 6.74 | 1.597 / 67.7 |  |
| 10 | -16.459 | 0.67 | air |  |
| 11 | 101.319 | 9.2 | 1.44 / 94.9 |  |
| 12 | -24.889 | 25.42 | air |  |
| 13 | 95.263 | 6.26 | 1.816 / 22.8 |  |
| 14 | -115.913 | 0.5 | air |  |
| 15 | 27.076 | 7.74 | 1.812 / 25.4 |  |
| 16 | 44.805 | 20.83 | air |  |
| 17 | -37.907 | 1.5 | 1.591 / 61.1 |  |
| 18 | 52.144 | 26.73 | air |  |
| 19 | -135.773 | 2 | 1.658 / 39.7 |  |
| 20 | 93.142 | 2.48 | air |  |
| 21 | -174.924 | 5.27 | 1.854 / 23.8 |  |
| 22 | -39.13 | 0.5 | air |  |
| 23 | 43.367 | 6.02 | 1.856 / 32.3 |  |
| 24 | -349.973 | 24.49 | air |  |
| 25 | infinity | 13.85 | air | stop |
| 26 | -27.767 | 2 | 1.768 / 26.5 |  |
| 27 | 66.244 | 4.06 | 1.597 / 67.7 |  |
| 28 | -31.732 | 3.94 | air |  |
| 29 | -19.383 | 1.5 | 1.725 / 34.7 |  |
| 30 | 95.059 | 6.37 | 1.597 / 67.7 |  |
| 31 | -30.892 | 0.5 | air |  |
| 32 | -85.334 | 3.54 | 1.597 / 67.7 |  |
| 33 | -46.532 | 0.5 | air |  |
| 34 | 67.107 | 9.34 | 1.597 / 67.7 |  |
| 35 | -42.842 | 0.5 | air |  |
| 36 | infinity | 3.4 | 1.585 / 59.4 | asphere |
| 37 | -112.4 | 2.5 | air |  |
| 38 | infinity | 32 | 1.518 / 64.1 | plane plate |
| 39 | infinity | 2 | air |  |
| 40 | infinity | 18 | 1.812 / 25.4 | plane plate |
| 41 | infinity | 13.46 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.0288E-06 | -4.8136E-10 | 1.0203E-11 | -1.2931E-14 | 1.602E-17 |
| 3 | 0 | 2.7333E-05 | -3.8931E-08 | 3.0928E-11 | 4.901E-14 | -7.9231E-17 |
| 4 | -0.73246 | 9.8048E-06 | 1.5646E-07 | -1.3118E-09 | 1.4005E-12 | 2.2631E-17 |
| 36 | 0 | -4.7344E-06 | -3.765E-10 | -6.809E-12 | 1.0441E-14 | -1.2792E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.794 | mm | 0.0352 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the aspheric terms printed for surface 37 belong to surface 36. That surface
  has the mark of an aspheric surface and is flat, and the printed curvature is 0.
- Table 1 of the patent prints 8.734 as focal length, the lens table 8.794. The lens has 8.79.
- The table was read by an AI from the text of the patent and traced before it was taken.
