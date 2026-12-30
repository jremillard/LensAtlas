# Zoom lens, 8 elements, 5.32 to 15.2 mm, f/2.88 to 5.07

- lens: US6924939B2/example-2
- source: US6924939B2
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.32 to 15.2
- f_number: 2.88 to 5.07
- half_field_deg: 32.15 to 12.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system, and image pick-up apparatus
incorporating such zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is
5.32 to 15.2 mm at f/2.88 to 5.07, with a half field of 32.15 to 12.45 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.32 | 2.88 | 32.15 | 14.32 | 2.92 | 1.87 | 0.62 | 1.641566 |
| 2 | 9.79 | not given | not given | 5.61 | 3.85 | 5.89 | 0.62 | 1.638776 |
| 3 | 15.2 | 5.07 | 12.45 | 1.62 | 2.67 | 12.01 | 0.62 | 1.640104 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 263.503 | 1.3 | 1.80238 / 40.8 | element 1 |
| 2 | 4.549 | 1.48 | air | asphere |
| 3 | 8.071 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 30 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 6.017 | 1.7 | 1.74013 / 49.2 | element 3, asphere |
| 7 | -58.8 | 0.6 | air |  |
| 8 | 12.727 | 1.9 | 1.804 / 46.6 | element 4 |
| 9 | -12.172 | 0.7 | 1.83243 / 25.4 | element 5 |
| 10 | 4.715 | d10 | air | asphere |
| 11 | 16.537 | 1.2 | 1.51633 / 64.1 | element 6 |
| 12 | 6125.345 | d12 | air |  |
| 13 | 24.797 | 1.2 | 1.761821 / 26.5 | element 7 |
| 14 | -38.094 | d14 | air |  |
| 15 | infinity | 2.3 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8156 | 1.7162E-04 | 6.78621E-07 | 2.35866E-08 | -3.13292E-09 |
| 6 | 0 | -3.07465E-04 | -1.1317E-05 | -7.97563E-09 | -7.86397E-09 |
| 10 | 0 | 1.26242E-03 | 1.00141E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.32 | mm | 0.0213 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 9.79 | mm | 0.0392 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 15.2 | mm | 0.0608 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
