# Projection zoom lens, 9 elements, 5.18 mm, f/2

- lens: US11550132B2/example-5
- source: US11550132B2
- example: Example 5, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.18
- f_number: 2
- half_field_deg: 67.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 9 elements with 4 aspheric surfaces. The focal length is 5.18 mm at f/2, with a half field of
67.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | object distance |
|---|---|---|---|---|---|
| 1 | 5.18 | 2 | 67.7 | 31.23 | 400 |
| 2 | 5.18 | 2 | 67.7 | 31.1 | 1000 |
| 3 | 5.18 | 2 | 67.7 | 31.44 | 200 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.858 | 3 | 1.53116 / 56.0 | asphere |
| 2 | 26.632 | 14.01 | air | asphere |
| 3 | 68.81 | 1.8 | 1.8515 / 40.8 |  |
| 4 | 15.146 | 10.67 | air |  |
| 5 | -49.175 | 2 | 1.84666 / 23.8 |  |
| 6 | -291.448 | d6 | air |  |
| 7 | 44.62 | 3.8 | 1.84666 / 23.8 |  |
| 8 | -164.721 | 8 | air |  |
| 9 | infinity | 13.29 | air | stop |
| 10 | -63.936 | 4.5 | 1.48749 / 70.2 |  |
| 11 | -12.748 | 1.2 | 1.8515 / 40.8 |  |
| 12 | -49.09 | 3.19 | air |  |
| 13 | 25.453 | 6.6 | 1.497 / 81.5 | asphere |
| 14 | -21.798 | 0.1 | air | asphere |
| 15 | 85.491 | 1 | 1.85025 / 30.1 |  |
| 16 | 15.706 | 8.5 | 1.59522 / 67.7 |  |
| 17 | -32.547 | 3 | air |  |
| 18 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 19 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 2.0387E-05 | -1.4715E-08 | 5.0859E-12 | 1.2408E-15 |
| 2 | 0 | 9.305E-06 | 5.6709E-08 | -1.1147E-10 | 0 |
| 13 | -0.1906 | -2.2445E-05 | 9.7313E-08 | -1.3733E-10 | 0 |
| 14 | -3.3181 | -1.2712E-05 | 8.4564E-08 | -3.897E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | Table 13 |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | Table 13 |
| f_3 | focal length | position 3 | 5.18 | mm | 0.0207 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -30.0 % at the edge.
- The three positions are the picture distances 400, 1000 and 200 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
