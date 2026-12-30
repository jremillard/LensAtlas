# Projection zoom lens, 9 elements, 5.18 mm, f/2

- lens: US11061308B2/example-2
- source: US11061308B2
- example: Example 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.18
- f_number: 2
- half_field_deg: 67.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 9 elements with 4 aspheric surfaces. The focal length is 5.18 mm at f/2, with a half field of
67.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | object distance |
|---|---|---|---|---|---|
| 1 | 5.18 | 2 | 67.4 | 3.24 | 400 |
| 2 | 5.18 | 2 | 67.4 | 3.1 | 1000 |
| 3 | 5.18 | 2 | 67.4 | 3.46 | 200 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 566.207 | 3 | 1.53116 / 56.0 | asphere |
| 2 | 27.748 | 9.77 | air | asphere |
| 3 | 60.64 | 1.8 | 1.8515 / 40.8 |  |
| 4 | 15.564 | 11.35 | air |  |
| 5 | -43.254 | 2 | 1.84666 / 23.8 |  |
| 6 | -305.669 | d6 | air |  |
| 7 | infinity | 45 | 1.51633 / 64.1 | plane plate |
| 8 | infinity | 2 | air |  |
| 9 | 33.199 | 3.8 | 1.62004 / 36.3 |  |
| 10 | 739.014 | 0.1 | air |  |
| 11 | 23.847 | 3.68 | 1.80518 / 25.4 |  |
| 12 | -69.862 | 1.2 | 1.8515 / 40.8 |  |
| 13 | 25.546 | 2 | air |  |
| 14 | infinity | 12.02 | air | stop |
| 15 | 33.473 | 8 | 1.497 / 81.5 |  |
| 16 | -12.868 | 1.3 | 1.85896 / 22.7 |  |
| 17 | -267.095 | 4.02 | air |  |
| 18 | 27.946 | 9 | 1.497 / 81.5 | asphere |
| 19 | -14.863 | 3 | air | asphere |
| 20 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 21 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.3857E-05 | -7.4869E-09 | 3.7381E-12 |
| 2 | 0 | -8.5468E-06 | 4.2432E-08 | -6.1728E-11 |
| 18 | -5.7661 | -1.8813E-06 | 4.8186E-09 | -7.3622E-12 |
| 19 | -0.5864 | 3.3312E-05 | -3.6921E-08 | 9.3453E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | Table 4 |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | Table 4 |
| f_3 | focal length | position 3 | 5.18 | mm | 0.0207 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -29.0 % at the edge.
- The three positions are the picture distances 400, 1000 and 200 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
