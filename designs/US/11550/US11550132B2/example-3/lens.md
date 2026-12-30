# Projection zoom lens, 11 elements, 4.8 mm, f/2

- lens: US11550132B2/example-3
- source: US11550132B2
- example: Example 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.8
- f_number: 2
- half_field_deg: 69.19
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 11 elements with 6 aspheric surfaces. The focal length is 4.8 mm at f/2, with a half field of
69.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d20 | object distance |
|---|---|---|---|---|---|
| 1 | 4.8 | 2 | 69.19 | 3.06 | 400 |
| 2 | 4.8 | 2 | 69.19 | 3.02 | 1000 |
| 3 | 4.8 | 2 | 69.19 | 3.11 | 200 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.133 | 2.4 | 1.53116 / 56.0 | asphere |
| 2 | 23.876 | 9.22 | air | asphere |
| 3 | 26.329 | 1.8 | 1.8515 / 40.8 |  |
| 4 | 14.216 | 4.31 | air |  |
| 5 | 23.868 | 1.5 | 1.84666 / 23.8 |  |
| 6 | 10.312 | 10.07 | air |  |
| 7 | -11.714 | 2 | 1.53116 / 56.0 | asphere |
| 8 | -22.47 | 1 | air | asphere |
| 9 | 22.338 | 6.55 | 1.68893 / 31.1 |  |
| 10 | -16.512 | 1.5 | 1.83481 / 42.7 |  |
| 11 | 8.32 | 8.99 | 1.72825 / 28.5 |  |
| 12 | -20.157 | 0.1 | air |  |
| 13 | infinity | 6.66 | air | stop |
| 14 | -58.391 | 4 | 1.58913 / 61.2 | asphere |
| 15 | -10.171 | 0.2 | air | asphere |
| 16 | -19.302 | 1.3 | 1.84666 / 23.8 |  |
| 17 | 18.297 | 7.2 | 1.497 / 81.5 |  |
| 18 | -16.46 | 0.2 | air |  |
| 19 | 65.556 | 8 | 1.48749 / 70.2 |  |
| 20 | -17.084 | d20 | air |  |
| 21 | infinity | 17 | 1.51633 / 64.1 | plane plate |
| 22 | infinity | 2.99 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.594E-05 | -7.2383E-08 | 8.1385E-11 | -2.5007E-14 |
| 2 | 0 | 4.0982E-05 | -6.7036E-08 | 0 | 0 |
| 7 | 0 | 6.9832E-04 | -3.7298E-06 | 1.7747E-08 | 2.4069E-11 |
| 8 | -1 | 5.6804E-04 | -2.5136E-06 | 0 | 0 |
| 14 | -1 | -1.1046E-04 | -2.0475E-07 | -7.4015E-09 | 0 |
| 15 | -0.4837 | 4.8531E-05 | -2.5217E-07 | -3.798E-09 | -4.3644E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | Table 7 |
| f_2 | focal length | position 2 | 4.8 | mm | 0.0192 | printed | Table 7 |
| f_3 | focal length | position 3 | 4.8 | mm | 0.0192 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table also marks surfaces 11 and 12 as aspheric, but no table gives terms for them; the
  picture is sharp with spheres.
- Strong distortion on purpose: the text gives -25.0 % at the edge.
- The three positions are the picture distances 400, 1000 and 200 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
