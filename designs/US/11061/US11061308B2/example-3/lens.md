# Projection zoom lens, 9 elements, 5.18 mm, f/2

- lens: US11061308B2/example-3
- source: US11061308B2
- example: Example 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.18
- f_number: 2
- half_field_deg: 67.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 9 elements with 4 aspheric surfaces. The focal length is 5.18 mm at f/2, with a half field of
67.8 degrees. The table gives 3 positions.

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
| 1 | 5.18 | 2 | 67.8 | 36.066 | 400 |
| 2 | 5.18 | 2 | 67.8 | 35.962 | 1000 |
| 3 | 5.18 | 2 | 67.8 | 36.265 | 200 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1870.676 | 3 | 1.53116 / 56.0 | asphere |
| 2 | 35.715 | 5.273 | air | asphere |
| 3 | 35.434 | 1.8 | 1.8515 / 40.8 |  |
| 4 | 17.506 | 9.902 | air |  |
| 5 | 268.58 | 2 | 1.8515 / 40.8 |  |
| 6 | 19.203 | d6 | air |  |
| 7 | 32.593 | 3 | 1.76182 / 26.5 |  |
| 8 | -147.321 | 9.855 | air |  |
| 9 | infinity | 6 | air | stop |
| 10 | 55.508 | 5.5 | 1.48749 / 70.2 |  |
| 11 | -12.367 | 2 | 1.8515 / 40.8 |  |
| 12 | 37.029 | 2 | air |  |
| 13 | 25.729 | 6.6 | 1.497 / 81.5 | asphere |
| 14 | -16.342 | 0.1 | air | asphere |
| 15 | 52.528 | 1 | 1.85896 / 22.7 |  |
| 16 | 22.684 | 8 | 1.497 / 81.5 |  |
| 17 | -21.453 | 3 | air |  |
| 18 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 19 | infinity | 2.998 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.9172E-05 | -1.7116E-08 | 1.224E-11 | -3.946E-15 | 1.3529E-19 |
| 2 | 0 | 3.9061E-06 | 2.9215E-08 | -5.7492E-11 | 8.1749E-15 | 1.6156E-17 |
| 13 | -3.4078 | -3.2265E-05 | 1.3933E-07 | -3.1067E-10 | 0 | 0 |
| 14 | -1.7863 | -2.7256E-05 | -2.6737E-08 | 1.1708E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | Table 7 |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | Table 7 |
| f_3 | focal length | position 3 | 5.18 | mm | 0.0207 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -30.0 % at the edge.
- The three positions are the picture distances 400, 1000 and 200 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The aspheric table names surfaces 18 and 19, as in example 2. The lens table marks 13 and 14, and
  only there the picture is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
