# Viewfinder, 12 elements, angular magnification 0.41 to 1.26

- lens: US5144349A/embodiment-5
- source: US5144349A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.2 to 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable magnification
finder optical system". It has 12 elements, 4 of the surfaces are aspheric. The angular
magnification is 0.41 to 1.26. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 25.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.41 | 27.2 | 20.788 | 1.751 | 0.449 |
| 2 | 0.70348 | not given | 9.183 | 8.046 | 5.759 |
| 3 | 1.26 | 8.8 | 0.459 | 3.934 | 18.595 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.1642 | 1 | 1.58362 / 30.37 | element 1 |
| 2 | 16.4835 | d2 | air | asphere |
| 3 | 6.0138 | 3.3 | 1.4926 / 58.02 | element 2, asphere |
| 4 | infinity | 0.3 | air |  |
| 5 | 16.8673 | 1.5053 | 1.58362 / 30.37 | element 3 |
| 6 | 5.6579 | d6 | air |  |
| 7 | 9.395 | 1.9067 | 1.4926 / 58.02 | element 4, asphere |
| 8 | 61.9176 | d8 | air |  |
| 9 | 20.9914 | 14.5 | 1.4926 / 58.02 | element 5 |
| 10 | -12.9629 | 1.5 | air |  |
| 11 | infinity | 30 | 1.4926 / 58.02 | element 6 |
| 12 | -66.3806 | 0.3 | air |  |
| 13 | 6.4227 | 2.4035 | 1.4926 / 58.02 | element 7, asphere |
| 14 | 52.2278 | 0.1089 | air |  |
| 15 | 4.5066 | 3 | 1.4926 / 58.02 | element 8 |
| 16 | 29.5073 | 0.8876 | air |  |
| 17 | -19.5167 | 1.5 | 1.80518 / 25.43 | element 9 |
| 18 | 3.3644 | 1 | air |  |
| 19 | 14.1612 | 12 | 1.4926 / 58.02 | element 10 |
| 20 | -7.0505 | 4.8013 | air |  |
| 21 | 8.3199 | 3.8 | 1.4926 / 58.02 | element 11 |
| 22 | 19.2157 | 22.5318 | air |  |
| 23 | 63.8227 | 2.9 | 1.4926 / 58.02 | element 12 |
| 24 | -10.8033 | 15 | air |  |
| 25 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.6016E-04 | -2.0408E-06 | 6.8511E-08 |
| 3 | 0 | -5.0618E-04 | 4.0113E-07 | -3.9997E-07 |
| 7 | 0 | -2.4422E-04 | -4.7637E-06 | 2.1689E-07 |
| 13 | 0 | -4.498E-04 | -7.8358E-06 | -1.8367E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.41 |  | 0.0127 | printed | Embodiment 5 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.26 |  | 0.107 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma_1` (calculated 0.4216),
  `gamma_3` (calculated 1.357). The dioptres agree, so the table itself is sound.
- The aspheric terms E, F and G are of 4th, 6th and 8th order; no conic constant is printed.
- d_20 is printed as d_0.
- With the printed numbers the light leaves with -0.52, -0.52, -0.52 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
