# Viewfinder, 6 elements, angular magnification 0.29 to 0.72

- lens: US5970266A/embodiment-4
- source: US5970266A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 33.53 to 13.31
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co. Ltd. from the patent "Real image mode variable magnification
finder". It has 6 elements, 6 of the surfaces are aspheric. The angular magnification is 0.29 to
0.72. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.29 | 33.53 | 9.06 | 3.84 | 0.6 |
| 2 | 0.47 | 20.55 | 4 | 4.75 | 4.76 |
| 3 | 0.72 | 13.31 | 1.34 | 1.95 | 10.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.514 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 9.303 | d2 | air |  |
| 3 | 6.103 | 1.72 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -524.349 | d4 | air | asphere |
| 5 | -13.628 | 2.77 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -5.197 | d6 | air | asphere |
| 7 | infinity | 14.67 | 1.52542 / 55.78 | element 4 |
| 8 | infinity | 1 | air |  |
| 9 | 9.102 | 29.5 | 1.52542 / 55.78 | element 5 |
| 10 | infinity | 1.55 | air |  |
| 11 | 12.554 | 2.1 | 1.49241 / 57.66 | element 6, asphere |
| 12 | -61.222 | 16.5 | air |  |
| 13 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.83504E-04 | -7.46906E-06 | -4.63678E-07 | 1.84215E-08 |
| 3 | 0 | -7.95554E-04 | -1.25771E-05 | 2.56948E-06 | -2.91441E-07 |
| 4 | 0 | -1.81018E-04 | 4.96163E-05 | -5.23055E-06 | -1.01716E-08 |
| 5 | 0 | -3.31806E-03 | 4.02877E-06 | -1.49531E-05 | 4.71839E-07 |
| 6 | 0 | -8.99499E-04 | 2.34611E-05 | -4.98694E-06 | 2.44622E-07 |
| 11 | 0 | -1.1936E-04 | 1.9029E-06 | -6.8942E-08 | 6.7482E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.29 |  | 0.006 | printed | Embodiment 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.47 |  | 0.006 | printed | Embodiment 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.72 |  | 0.006 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a pupil diameter of 5 mm. It is that of the pupil of the eye, the last surface.
- The two thick blocks are the prisms that turn the image, unfolded; the curved face between them is
  the field lens.
- With the printed numbers the light leaves with -0.67, -0.63, -0.44 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
