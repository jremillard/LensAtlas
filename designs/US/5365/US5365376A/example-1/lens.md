# Zoom lens, 6 elements, 36.2 to 101.5 mm, f/4.1 to 8.8

- lens: US5365376A/example-1
- source: US5365376A
- example: Example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.5
- f_number: 4.1 to 8.8
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 36.2 to 101.5 mm at f/4.1 to 8.8, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 30.9 | 2 | 8.32 | 16.65 | 6.785321 |
| 2 | 63.84 | not given | not given | 1.18 | 8.14 | 7.09 | 32.45783 |
| 3 | 101.5 | 8.8 | 12 | 1.93 | 7.38 | 2.51 | 66.91776 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.60311 / 60.7 | element 1 |
| 2 | 45.651 | d2 | air |  |
| 3 | 24.178 | 1.5 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 19.52 | d4 | air |  |
| 5 | 95.414 | 5 | 1.497 / 81.6 | element 3 |
| 6 | -9.695 | 1.5 | 1.834 / 37.2 | element 4 |
| 7 | -12.299 | 1 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -68.986 | 3.5 | 1.59551 / 39.2 | element 5 |
| 10 | -26.5 | 4.64 | air | asphere |
| 11 | -13.971 | 1.7 | 1.6968 / 55.5 | element 6 |
| 12 | 206.234 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.43765E-05 | -2.81409E-07 | -1.36697E-09 | -9.28334E-12 |
| 7 | 0 | 1.4044E-05 | 5.14255E-08 | 0 | 0 |
| 10 | 0 | -3.21458E-05 | -1.00841E-07 | -2.99727E-10 | -3.58134E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 63.84 | mm | 0.255 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r6 = 9.695. The minus sign is lost: with -9.695 all three printed focal lengths
  follow, and examples 2 and 3 have a negative r6.
- The text prints n1 = 1.603111, one digit too many; read as 1.60311.
- The focal length of the short end is 36.19 in the head of the table and 36.20 in its list.
- The table was read by an AI from the text of the patent and traced before it was taken.
