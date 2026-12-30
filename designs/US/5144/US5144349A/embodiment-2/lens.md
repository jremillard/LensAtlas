# Viewfinder, 6 elements, angular magnification 0.45 to 0.79

- lens: US5144349A/embodiment-2
- source: US5144349A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.5 to 14.95
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable magnification
finder optical system". It has 6 elements, 4 of the surfaces are aspheric. The angular magnification
is 0.45 to 0.79. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.45 | 26.5 | 5.666 | 2.929 | 1 |
| 2 | 0.57526 | not given | 3.187 | 3.555 | 2.853 |
| 3 | 0.79 | 14.95 | 1 | 2.678 | 5.917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.8836 | 1 | 1.58362 / 30.37 | element 1 |
| 2 | 12.6197 | d2 | air | asphere |
| 3 | 2.9302 | 2.8486 | 1.4923 / 57.71 | element 2, asphere |
| 4 | 3.0113 | d4 | air |  |
| 5 | 5.5548 | 2.2399 | 1.4923 / 57.71 | element 3, asphere |
| 6 | -36.5869 | d6 | air |  |
| 7 | infinity | 11.5 | 1.4923 / 57.71 | element 4 |
| 8 | infinity | 2 | air |  |
| 9 | 10.159 | 30 | 1.4923 / 57.71 | element 5 |
| 10 | infinity | 0.7 | air |  |
| 11 | 11.6901 | 2.6163 | 1.4923 / 57.71 | element 6, asphere |
| 12 | -91.2652 | 15 | air |  |
| 13 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.4981E-04 | 6.1371E-05 | -8.3405E-07 |
| 3 | 0 | -3.5455E-03 | -1.0891E-04 | -4.271E-05 |
| 5 | 0 | -1.1841E-03 | 7.5238E-07 | -5.441E-07 |
| 11 | 0 | -1.0537E-04 | 1.3226E-06 | -1.7672E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.45 |  | 0.0178 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.79 |  | 0.0073 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma_1` (calculated 0.4662),
  `gamma_3` (calculated 0.7834). The dioptres agree, so the table itself is sound.
- The aspheric terms E, F and G are of 4th, 6th and 8th order; no conic constant is printed.
- F of surface 11 is printed as "1.3226 x 10^-5". All other terms have the form 0.12345, so 0.13226
  x 10^-5 is meant and used; the aberrations of the eyepiece become three times smaller with it.
- The table of spaces calls the variable spaces d_2, d_6 and d_8; they are d_2, d_4 and d_6 of the
  lens table.
- With the printed numbers the light leaves with -0.48, -0.47, -0.44 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
