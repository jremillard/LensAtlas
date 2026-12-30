# Zoom projection lens, 12 elements, 332.28 to 537.93 mm, f/3.9 to 4.5

- lens: US5600490A/example-2
- source: US5600490A
- example: Numerical Example 2 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 332.28 to 537.93
- f_number: 3.9 to 4.5
- half_field_deg: 13.95 to 8.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens for projecting video
image". It has 12 elements and 3 aspheric surfaces. The focal length is 332.28 to 537.93 mm at f/3.9
to 4.5, with a half field of 13.95 to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 332.28 | 3.9 | 13.95 | 18.63 | 86.96 | 5 | 390.0541 |
| 2 | 431.8 | not given | not given | 22.45 | 39.24 | 48.9 | 390.0277 |
| 3 | 537.93 | 4.5 | 8.7 | 27.33 | 2.59 | 80.68 | 389.9544 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.662 | 6.5 | 1.64769 / 33.8 | element 1 |
| 2 | 102.228 | 0.04 | air |  |
| 3 | 102.234 | 30.74 | 1.497 / 81.6 | element 2 |
| 4 | -627.594 | 0.2 | air |  |
| 5 | 103.661 | 7.15 | 1.48749 / 70.2 | element 3, asphere |
| 6 | 134.867 | d6 | air |  |
| 7 | 127.896 | 4 | 1.60311 / 60.7 | element 4, asphere |
| 8 | 57.906 | 25.31 | air |  |
| 9 | -98.662 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | 251.551 | 1.17 | air |  |
| 11 | 158.777 | 9.5 | 1.80518 / 25.4 | element 6 |
| 12 | 2311.826 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 220.057 | 7.44 | 1.62299 / 58.2 | element 7 |
| 15 | 1771.463 | 11.02 | air |  |
| 16 | -103.691 | 4.5 | 1.59551 / 39.2 | element 8 |
| 17 | -138.362 | 42.87 | air |  |
| 18 | -1475.218 | 4.8 | 1.68893 / 31.1 | element 9 |
| 19 | 229.497 | 4.39 | air |  |
| 20 | 810.349 | 11.66 | 1.48749 / 70.2 | element 10 |
| 21 | -194.378 | 0.2 | air |  |
| 22 | 302.259 | 16.71 | 1.48749 / 70.2 | element 11 |
| 23 | -189.87 | d23 | air | asphere |
| 24 | infinity | 15 | 1.51633 / 64.2 | element 12 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.30839 | 1.51254E-09 | -3.23557E-12 | 8.35699E-17 |
| 7 | 0.482669 | 6.94841E-08 | 8.89238E-12 | -4.1072E-15 |
| 23 | 2.1527 | 3.11381E-08 | 1.08856E-12 | -2.10636E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 332.28 | mm | 1.33 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 431.8 | mm | 1.73 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 537.93 | mm | 2.15 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays in place within 0.1 mm at all printed positions, which confirms the table.
- Real rays at full aperture and at the edge of the field show that K is the usual conic constant,
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
