# Viewfinder, 7 elements, angular magnification 0.44 to 1.2

- lens: US5144349A/embodiment-3
- source: US5144349A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.7 to 9.8
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable magnification
finder optical system". It has 7 elements, 4 of the surfaces are aspheric. The angular magnification
is 0.44 to 1.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.44 | 26.7 | 15.928 | 2.018 | 12.221 |
| 2 | 0.75375 | not given | 6.986 | 6.32 | 16.861 |
| 3 | 1.2 | 9.8 | 1.229 | 1.855 | 27.083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.4139 | 1.56 | 1.58362 / 30.37 | element 1 |
| 2 | 18.0604 | d2 | air | asphere |
| 3 | 8.469 | 4.022 | 1.4923 / 57.71 | element 2, asphere |
| 4 | -17.1715 | 0.3873 | air |  |
| 5 | 21.1772 | 1 | 1.58362 / 30.37 | element 3 |
| 6 | 8.2486 | d6 | air |  |
| 7 | 12.8699 | 1.6024 | 1.4923 / 57.71 | element 4, asphere |
| 8 | 28.2815 | d8 | air |  |
| 9 | 11.9246 | 3 | 1.4923 / 57.71 | element 5 |
| 10 | infinity | 2.5 | air |  |
| 11 | infinity | 33.7221 | 1.4923 / 57.71 | element 6 |
| 12 | infinity | 2.1 | air |  |
| 13 | 16.581 | 2.8 | 1.4923 / 57.71 | element 7, asphere |
| 14 | -48.918 | 16.3 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.5328E-04 | 1.0667E-05 | -2.2246E-07 |
| 3 | 0 | -4.1896E-04 | 6.0583E-06 | -1.6789E-07 |
| 7 | 0 | 2.0847E-05 | -7.7204E-06 | 2.2006E-07 |
| 13 | 0 | -5.1692E-05 | 5.3472E-07 | -8.6017E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.44 |  | 0.0139 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.2 |  | 0.0343 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma_1` (calculated 0.4526),
  `gamma_3` (calculated 1.169). The dioptres agree, so the table itself is sound.
- The aspheric terms E, F and G are of 4th, 6th and 8th order; no conic constant is printed.
- F of surface 13 is printed as 0.53472 x 10^-4. Embodiment 4 prints 0.53472 x 10^-6 with the same G
  for its eyepiece; with 10^-4 the aberrations are 15 times larger. 10^-6 is used.
- The text prints d_6 as "11 2.018"; the 11 is a printing fault.
- With the printed numbers the light leaves with -0.5, -0.5, -0.5 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
