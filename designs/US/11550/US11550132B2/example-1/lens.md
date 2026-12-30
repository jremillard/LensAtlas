# Projection zoom lens, 13 elements, 5.38 mm, f/2

- lens: US11550132B2/example-1
- source: US11550132B2
- example: Example 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.38
- f_number: 2
- half_field_deg: 71.31
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 13 elements with 4 aspheric surfaces. The focal length is 5.38 mm at f/2, with a half field of
71.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | object distance |
|---|---|---|---|---|---|
| 1 | 5.38 | 2 | 71.31 | 33.51 | 500 |
| 2 | 5.38 | 2 | 71.31 | 33.38 | 1000 |
| 3 | 5.38 | 2 | 71.31 | 33.62 | 300 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.021 | 2.4 | 1.91082 / 35.3 |  |
| 2 | 31.318 | 8.81 | air |  |
| 3 | 39.417 | 1.8 | 1.816 / 46.6 |  |
| 4 | 22.895 | 9.89 | air |  |
| 5 | 62.295 | 2 | 1.618 / 63.3 |  |
| 6 | 18.626 | 7.66 | air |  |
| 7 | 19.494 | 2 | 1.53116 / 56.0 | asphere |
| 8 | 10.554 | d8 | air | asphere |
| 9 | 45.78 | 2 | 1.834 / 37.2 |  |
| 10 | 14.745 | 6 | 1.62004 / 36.3 |  |
| 11 | -24.938 | 2 | 1.834 / 37.2 |  |
| 12 | -256.847 | 0.67 | air |  |
| 13 | 57.066 | 2.6 | 1.84666 / 23.8 |  |
| 14 | -71.889 | 1.5 | air |  |
| 15 | infinity | 15 | air | stop |
| 16 | -239.088 | 3.5 | 1.82115 / 24.1 | asphere |
| 17 | -15.735 | 0.1 | air | asphere |
| 18 | -24.717 | 1.3 | 1.84666 / 23.8 |  |
| 19 | 16.315 | 6.84 | 1.497 / 81.5 |  |
| 20 | -20.569 | 0.2 | air |  |
| 21 | -38.643 | 1.2 | 1.84666 / 23.8 |  |
| 22 | -358.7 | 0.2 | air |  |
| 23 | 43.122 | 8.01 | 1.48749 / 70.2 |  |
| 24 | -18.098 | 3 | air |  |
| 25 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 26 | infinity | 3.01 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 6.7013E-06 | -4.0543E-08 | 4.3219E-12 |
| 8 | -1.7808 | 8.7386E-05 | -3.3775E-07 | 3.5498E-10 |
| 16 | -0.595 | -2.184E-05 | -8.7172E-08 | 9.5653E-11 |
| 17 | -1.662 | 1.9878E-06 | -1.1155E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.38 | mm | 0.0215 | printed | Table 1 |
| f_2 | focal length | position 2 | 5.38 | mm | 0.0215 | printed | Table 1 |
| f_3 | focal length | position 3 | 5.38 | mm | 0.0215 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -40.0 % at the edge.
- The three positions are the picture distances 500, 1000 and 300 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
