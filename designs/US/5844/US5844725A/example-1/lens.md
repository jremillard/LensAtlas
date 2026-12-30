# Zoom lens, 8 elements, 28.98 to 67.99 mm, f/5.7 to 8

- lens: US5844725A/example-1
- source: US5844725A
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 67.99
- f_number: 5.7 to 8
- half_field_deg: 36.75 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and 1 aspheric
surface. The focal length is 28.98 to 67.99 mm at f/5.7 to 8, with a half field of 36.75 to 17.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 28.98 | 5.7 | 36.75 | 11.62 | 6.284516 |
| 2 | 45.18 | not given | not given | 5.76 | 22.71473 |
| 3 | 67.99 | 8 | 17.65 | 2.24 | 45.90798 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.49 | 1.5 | 1.62004 / 36.3 | element 1 |
| 2 | 204.61 | 1.41 | air |  |
| 3 | -15.75 | 1.28 | 1.6691 / 55.4 | element 2 |
| 4 | 55.37 | 2.06 | air | asphere |
| 5 | 54.69 | 2.65 | 1.48749 / 70.2 | element 3 |
| 6 | -18.73 | 0.19 | air |  |
| 7 | 42.69 | 0.89 | 1.84666 / 23.8 | element 4 |
| 8 | 24.85 | 3.52 | 1.48749 / 70.2 | element 5 |
| 9 | -12.32 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -53.46 | 3.88 | 1.58144 / 40.8 | element 6 |
| 12 | -13.66 | 1.55 | air |  |
| 13 | -12.67 | 1.2 | 1.713 / 53.8 | element 7 |
| 14 | -48.46 | 2.85 | air |  |
| 15 | -15.53 | 1.3 | 1.713 / 53.8 | element 8 |
| 16 | -90.34 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.582E-04 | 1.291E-06 | 6.793E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 45.18 | mm | 0.181 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 67.99 | mm | 0.272 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
