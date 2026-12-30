# Zoom lens, 8 elements, 5.53 to 15.81 mm, f/2.88 to 5.1

- lens: US6924939B2/example-3
- source: US6924939B2
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.53 to 15.81
- f_number: 2.88 to 5.1
- half_field_deg: 31.2 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system, and image pick-up apparatus
incorporating such zoom lens system". It has 8 elements and 3 aspheric surfaces. The focal length is
5.53 to 15.81 mm at f/2.88 to 5.1, with a half field of 31.2 to 11.95 degrees. The table gives 3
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
| 1 | 5.53 | 2.88 | 31.2 | 14.17 | 2.93 | 2.07 | 0.62 | 1.641474 |
| 2 | 10.19 | not given | not given | 5.55 | 3.88 | 6.17 | 0.62 | 1.621521 |
| 3 | 15.81 | 5.1 | 11.95 | 1.61 | 2.67 | 12.41 | 0.62 | 1.607751 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 387.456 | 1.3 | 1.80238 / 40.8 | element 1 |
| 2 | 4.546 | 1.34 | air | asphere |
| 3 | 7.799 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 30 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 6.131 | 1.7 | 1.74013 / 49.2 | element 3, asphere |
| 7 | -41.065 | 0.54 | air |  |
| 8 | 13.978 | 2.04 | 1.804 / 46.6 | element 4 |
| 9 | -7.162 | 0.7 | 1.83243 / 27.1 | element 5 |
| 10 | 4.823 | d10 | air | asphere |
| 11 | 25.496 | 1.2 | 1.772499 / 49.6 | element 6 |
| 12 | 9164.339 | d12 | air |  |
| 13 | 26.209 | 1.2 | 1.805181 / 25.4 | element 7 |
| 14 | -41.698 | d14 | air |  |
| 15 | infinity | 2.3 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.41583 | 9.76072E-04 | -9.03089E-08 | -6.9895E-08 | -6.63746E-10 |
| 6 | 0 | -3.38751E-04 | -6.68862E-06 | -9.09232E-07 | 5.06617E-08 |
| 10 | 0 | 1.14242E-03 | 8.25156E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.53 | mm | 0.0221 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 10.19 | mm | 0.0408 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 15.81 | mm | 0.0632 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
