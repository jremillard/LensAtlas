# Wide-angle lens, 9 elements, 1.737 mm, f/2

- lens: US10203487B2/example-2
- source: US10203487B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.737
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Seiko Epson from the patent "Imaging lens system, imaging apparatus and
projector". It has 9 elements with 2 aspheric surfaces. The focal length is 1.737 mm at f/2, with a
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
| 1 | 17.533 | 1 | 1.816 / 46.62 |  |
| 2 | 8.672 | 2.836 | air |  |
| 3 | 15.146 | 0.9 | 1.816 / 46.62 |  |
| 4 | 6.344 | 2.625 | air |  |
| 5 | 26.438 | 0.8 | 1.8061 / 40.93 |  |
| 6 | 6.169 | 4.151 | air |  |
| 7 | 30.091 | 2.2 | 1.92286 / 20.88 |  |
| 8 | -12.306 | 3.516 | air |  |
| 9 | -5.943 | 0.995 | 1.58913 / 61.15 | asphere |
| 10 | -4.013 | 0.1 | air | asphere |
| 11 | infinity | 0.677 | air | stop |
| 12 | -4.275 | 0.7 | 1.80809 / 22.76 |  |
| 13 | 8.879 | 3.2 | 1.59522 / 67.73 |  |
| 14 | -4.323 | 0.2 | air |  |
| 15 | 94.574 | 2 | 1.618 / 63.33 |  |
| 16 | -9.738 | 0.1 | air |  |
| 17 | 18.254 | 2 | 1.59522 / 67.73 |  |
| 18 | -16.277 | 1 | air |  |
| 19 | infinity | 1.8 | 1.51633 / 64.14 | plane plate |
| 20 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | -13.1674 | -1.0182E-03 | 1.3932E-03 |
| 10 | -2.8701 | 4.699E-03 | 9.4454E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.737 | mm | 0.00695 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
