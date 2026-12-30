# Viewfinder, 5 elements, angular magnification 0.4 to 0.75

- lens: US5144349A/embodiment-4
- source: US5144349A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 32.8 to 17.55
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable magnification
finder optical system". It has 5 elements, 3 of the surfaces are aspheric. The angular magnification
is 0.4 to 0.75. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 32.8 | 10.324 | 1.674 | 15.065 |
| 2 | 0.5439 | not given | 3.923 | 4.819 | 18.32 |
| 3 | 0.75 | 17.55 | 0.856 | 4.336 | 21.87 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.182 | 1.56 | 1.58362 / 30.37 | element 1 |
| 2 | 19.9285 | d2 | air |  |
| 3 | 4.7767 | 3.276 | 1.49216 / 57.5 | element 2, asphere |
| 4 | 5.0369 | d4 | air |  |
| 5 | 10.502 | 2.6 | 1.49216 / 57.5 | element 3, asphere |
| 6 | -12.5581 | d6 | air |  |
| 7 | 11.4942 | 33.6465 | 1.49216 / 57.5 | element 4 |
| 8 | infinity | 2.1 | air |  |
| 9 | 23.4957 | 2.8 | 1.49216 / 57.5 | element 5, asphere |
| 10 | -26.75 | 16.3 | air |  |
| 11 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.0018E-04 | -7.0979E-07 | -1.8476E-06 |
| 5 | 0 | -3.3777E-04 | 8.2249E-06 | -5.9676E-07 |
| 9 | 0 | -3.2497E-05 | 5.3472E-07 | -8.6017E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0069 | printed | Embodiment 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.75 |  | 0.0332 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma_1` (calculated 0.4063),
  `gamma_3` (calculated 0.7198). The dioptres agree, so the table itself is sound.
- The aspheric terms E, F and G are of 4th, 6th and 8th order; no conic constant is printed.
- The table of spaces calls the variable spaces d_2, d_6 and d_8; they are d_2, d_4 and d_6 of the
  lens table.
- With the printed numbers the light leaves with -0.52, -0.52, -0.52 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
