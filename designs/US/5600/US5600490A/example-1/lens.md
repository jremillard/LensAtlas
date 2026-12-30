# Zoom projection lens, 13 elements, 332.18 to 538.06 mm, f/3.9 to 4.5

- lens: US5600490A/example-1
- source: US5600490A
- example: Numerical Example 1 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 332.18 to 538.06
- f_number: 3.9 to 4.5
- half_field_deg: 13.95 to 8.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens for projecting video
image". It has 13 elements and 3 aspheric surfaces. The focal length is 332.18 to 538.06 mm at f/3.9
to 4.5, with a half field of 13.95 to 8.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d25 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 332.18 | 3.9 | 13.95 | 8.46 | 95.45 | 5 | 376.4585 |
| 2 | 420.87 | not given | not given | 9.31 | 46.48 | 53.11 | 376.4765 |
| 3 | 538.06 | 4.5 | 8.7 | 14.46 | 3.53 | 90.92 | 376.4948 |
| 4 | 370.69 | not given | not given | 7.65 | 70.48 | 30.77 | 376.4783 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.153 | 7.2 | 1.64769 / 33.8 | element 1 |
| 2 | 93.623 | 0.04 | air |  |
| 3 | 93.625 | 32 | 1.497 / 81.6 | element 2 |
| 4 | infinity | 3 | air |  |
| 5 | 1888.468 | 9 | 1.497 / 81.6 | element 3 |
| 6 | -786.327 | 1 | air |  |
| 7 | 96.74 | 9 | 1.60311 / 60.7 | element 4, asphere |
| 8 | 101.405 | d8 | air |  |
| 9 | 132.593 | 4 | 1.60311 / 60.7 | element 5, asphere |
| 10 | 59.833 | 24.51 | air |  |
| 11 | -103.743 | 4 | 1.6968 / 55.5 | element 6 |
| 12 | 246.03 | 1.17 | air |  |
| 13 | 152.584 | 9.5 | 1.80518 / 25.4 | element 7 |
| 14 | 1822.449 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 229.55 | 8.5 | 1.63854 / 55.4 | element 8 |
| 17 | -4881.298 | 10.58 | air |  |
| 18 | -103.395 | 4.5 | 1.58144 / 40.8 | element 9 |
| 19 | -151.422 | 32.83 | air |  |
| 20 | -1491.458 | 4.8 | 1.69895 / 30.1 | element 10 |
| 21 | 229.497 | 5.22 | air |  |
| 22 | 1655.739 | 11.6 | 1.48749 / 70.2 | element 11 |
| 23 | -218.76 | 0.2 | air |  |
| 24 | 345.168 | 18 | 1.48749 / 70.2 | element 12 |
| 25 | -151 | d25 | air | asphere |
| 26 | infinity | 15 | 1.51633 / 64.2 | element 13 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.313155 | 2.324E-10 | -1.7032E-12 | -3.51876E-16 | -4.50171E-20 |
| 9 | 0.285233 | 6.4464E-08 | -1.87939E-12 | -2.72072E-15 | 1.85391E-19 |
| 25 | 0.349161 | 1.53605E-08 | 3.36534E-13 | -7.86741E-16 | 1.07456E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 332.18 | mm | 1.33 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 420.87 | mm | 1.68 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 538.06 | mm | 2.15 | printed | Numerical Example 1 in text.md |
| f_4 | focal length | position 4 | 370.69 | mm | 1.48 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays in place within 0.04 mm at all printed positions, which confirms the table.
- Real rays at full aperture and at the edge of the field show that K is the usual conic constant,
  as printed.
- The fourth position (370.69 mm) stands last in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
