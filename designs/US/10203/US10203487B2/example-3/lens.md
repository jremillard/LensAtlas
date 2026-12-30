# Wide-angle lens, 8 elements, 1.69 mm, f/2

- lens: US10203487B2/example-3
- source: US10203487B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.69
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Seiko Epson from the patent "Imaging lens system, imaging apparatus and
projector". It has 8 elements with 4 aspheric surfaces. The focal length is 1.69 mm at f/2, with a
half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.612 | 1 | 1.816 / 46.62 |  |
| 2 | 6.588 | 2.634 | air |  |
| 3 | 13.352 | 0.9 | 1.816 / 46.62 |  |
| 4 | 4.33 | 2.519 | air |  |
| 5 | 337.762 | 0.8 | 1.83481 / 42.72 |  |
| 6 | 5.571 | 1.821 | air |  |
| 7 | 27.505 | 2 | 1.92286 / 20.88 |  |
| 8 | -8.81 | 2.226 | air |  |
| 9 | -9.957 | 1.604 | 1.55332 / 71.68 | asphere |
| 10 | -4.809 | 1.131 | air | asphere |
| 11 | infinity | 1.581 | air | stop |
| 12 | -9.179 | 0.7 | 1.92286 / 20.88 |  |
| 13 | 6.161 | 2.084 | 1.618 / 63.39 |  |
| 14 | -10.068 | 0.2 | air |  |
| 15 | 7.493 | 3.8 | 1.55332 / 71.68 | asphere |
| 16 | -3.937 | 1 | air | asphere |
| 17 | infinity | 1.8 | 1.51633 / 64.14 | plane plate |
| 18 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -2.0231E-05 | 1.5191E-04 | -8.0932E-07 |
| 10 | -0.7927 | 7.2589E-04 | 5.2675E-05 | 0 |
| 15 | -9.044 | 2.9563E-04 | -1.24E-05 | 0 |
| 16 | -0.4264 | 1.9975E-03 | -1.7495E-05 | 1.7823E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.69 | mm | 0.00676 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A8 of surface 16 as -1.7823E-06. The sign is a misprint: with it the picture is
  blurred beyond 60 degrees and the image height at 80 degrees is 4.5 % too small. With +1.7823E-06
  the lens is sharp up to 80 degrees, and the image heights agree with the distortion in table 12 of
  the patent (0.08, 0.23, 0.46 and 0.44 % at 20, 40, 60 and 80 degrees) within the rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
