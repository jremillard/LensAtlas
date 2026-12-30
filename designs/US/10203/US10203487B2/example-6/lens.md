# Wide-angle lens, 9 elements, 1.693 mm, f/2.1

- lens: US10203487B2/example-6
- source: US10203487B2
- example: Example 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.693
- f_number: 2.1
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Seiko Epson from the patent "Imaging lens system, imaging apparatus and
projector". It has 9 elements with 3 aspheric surfaces. The focal length is 1.693 mm at f/2.1, with
a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.286 | 1 | 1.816 / 46.62 |  |
| 2 | 7.233 | 2.718 | air |  |
| 3 | 13.882 | 0.9 | 1.816 / 46.62 |  |
| 4 | 5.01 | 2.514 | air |  |
| 5 | 54.194 | 0.8 | 1.8061 / 40.93 |  |
| 6 | 5.32 | 1.019 | air |  |
| 7 | 14.907 | 3 | 1.92286 / 20.88 | asphere |
| 8 | -6.286 | 0.9 | 1.83481 / 42.72 |  |
| 9 | -45.046 | 4.281 | air |  |
| 10 | 6.436 | 1 | 1.59282 / 68.62 |  |
| 11 | -7.721 | 0 | air |  |
| 12 | infinity | 1.321 | air | stop |
| 13 | -3.875 | 0.7 | 1.92286 / 20.88 |  |
| 14 | 16.046 | 1.758 | 1.6935 / 53.34 |  |
| 15 | -7.926 | 0.1 | air |  |
| 16 | 13.584 | 2.6 | 1.72903 / 54.04 | asphere |
| 17 | -4.788 | 1 | air | asphere |
| 18 | infinity | 1.8 | 1.51633 / 64.14 | plane plate |
| 19 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 9.3788 | 2.398E-04 | -4.7141E-06 |
| 16 | -20.43 | -7.8752E-04 | -3.6927E-05 |
| 17 | -0.8149 | 6.2717E-04 | -4.9594E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.693 | mm | 0.00677 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
