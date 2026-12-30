# Projection zoom lens, 10 elements, 5.8 mm, f/2

- lens: US11550132B2/example-4
- source: US11550132B2
- example: Example 4, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.8
- f_number: 2
- half_field_deg: 62.45
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 10 elements with 6 aspheric surfaces. The focal length is 5.8 mm at f/2, with a half field of
62.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d18 | object distance |
|---|---|---|---|---|---|
| 1 | 5.8 | 2 | 62.45 | 3.07 | 500 |
| 2 | 5.8 | 2 | 62.45 | 3.03 | 1000 |
| 3 | 5.8 | 2 | 62.45 | 3.11 | 300 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.62 | 2.4 | 1.53116 / 56.0 | asphere |
| 2 | 18.617 | 11.57 | air | asphere |
| 3 | 40.907 | 1.8 | 1.7552 / 27.5 |  |
| 4 | 13.318 | 6.45 | air |  |
| 5 | -79.843 | 2 | 1.53116 / 56.0 | asphere |
| 6 | 63.354 | 9.56 | air | asphere |
| 7 | 63.155 | 4 | 1.69895 / 30.1 |  |
| 8 | -11.513 | 1.2 | 1.744 / 44.8 |  |
| 9 | 8.742 | 5.5 | 1.71736 / 29.5 |  |
| 10 | -36.779 | 1.8 | air |  |
| 11 | infinity | 7 | air | stop |
| 12 | -76.392 | 3.02 | 1.58913 / 61.2 | asphere |
| 13 | -12.149 | 0.2 | air | asphere |
| 14 | -20.654 | 1.3 | 1.84666 / 23.8 |  |
| 15 | 23.702 | 5.97 | 1.497 / 81.5 |  |
| 16 | -17.014 | 0.2 | air |  |
| 17 | 58.689 | 7.03 | 1.48749 / 70.2 |  |
| 18 | -17.508 | d18 | air |  |
| 19 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 20 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.5511E-05 | -7.4822E-08 | 4.5157E-11 | 0 |
| 2 | 0 | 2.3257E-05 | 3.321E-07 | -9.7939E-10 | 0 |
| 5 | 0 | 2.1301E-04 | -6.4287E-07 | 1.2866E-10 | 1.2352E-13 |
| 6 | -1 | 2.6592E-04 | -5.9629E-07 | 2.0815E-09 | -3.9673E-11 |
| 12 | -1 | -1.2795E-04 | -1.8897E-07 | -2.5335E-08 | 2.3883E-11 |
| 13 | -0.3517 | 5.7043E-06 | -5.7737E-07 | -4.177E-09 | -1.6847E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Table 10 |
| f_2 | focal length | position 2 | 5.8 | mm | 0.0232 | printed | Table 10 |
| f_3 | focal length | position 3 | 5.8 | mm | 0.0232 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -14.5 % at the edge.
- The three positions are the picture distances 500, 1000 and 300 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
