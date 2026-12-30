# Viewfinder, 7 elements, angular magnification 0.49 to 1.13

- lens: US5144349A/embodiment-1
- source: US5144349A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.25 to 10.4
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable magnification
finder optical system". It has 7 elements, 4 of the surfaces are aspheric. The angular magnification
is 0.49 to 1.13. The table gives 3 positions.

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
| 1 | 0.49 | 24.25 | 11.029 | 1.728 | 1.466 |
| 2 | 0.72433 | not given | 5.768 | 4.559 | 3.895 |
| 3 | 1.13 | 10.4 | 1 | 3.855 | 9.367 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.96 | 1 | 1.58362 / 30.37 | element 1 |
| 2 | 21.8554 | d2 | air | asphere |
| 3 | 5.2373 | 2.5594 | 1.4923 / 57.71 | element 2, asphere |
| 4 | -29.3871 | 0.2 | air |  |
| 5 | 10.6419 | 1.5565 | 1.58362 / 30.37 | element 3 |
| 6 | 4.3859 | d6 | air |  |
| 7 | 6.7023 | 1.5147 | 1.4923 / 57.71 | element 4, asphere |
| 8 | 18.9477 | d8 | air |  |
| 9 | infinity | 11.5 | 1.4923 / 57.71 | element 5 |
| 10 | infinity | 2 | air |  |
| 11 | 10.6666 | 30 | 1.4923 / 57.71 | element 6 |
| 12 | infinity | 0.7 | air |  |
| 13 | 11.8454 | 2.2473 | 1.4923 / 57.71 | element 7, asphere |
| 14 | -82.8135 | 15 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.8872E-04 | 1.8942E-05 | -7.7279E-07 |
| 3 | 0 | -9.0226E-04 | 5.5752E-06 | -1.4667E-06 |
| 7 | 0 | -2.8709E-04 | -4.3221E-06 | -1.5985E-07 |
| 13 | 0 | -1.2848E-04 | 4.336E-07 | -8.5149E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.49 |  | 0.0067 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.13 |  | 0.0206 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma_1` (calculated 0.4961),
  `gamma_3` (calculated 1.111). The dioptres agree, so the table itself is sound.
- The aspheric terms E, F and G are of 4th, 6th and 8th order; no conic constant is printed.
- With the printed numbers the light leaves with -0.5, -0.5, -0.5 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
