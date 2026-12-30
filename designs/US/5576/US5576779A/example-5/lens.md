# Zoom viewfinder, example 5, magnification 0.58 to 1.03

- lens: US5576779A/example-5
- source: US5576779A
- example: Numerical example 5, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder with a real picture for a camera by Canon, from the patent "Camera system". The
prisms that turn the picture upright are listed as plane blocks of glass, so the light path is
unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.58 | 8.5 | 17.55 |
| 2 | 1.03 | 3.62 | 38.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.62 | 1.2 | 1.49171 / 57.4 | element 1 |
| 2 | 19.89 | d2 | air |  |
| 3 | 32.52 | 3.8 | 1.49171 / 57.4 | element 2 |
| 4 | -11 | d4 | air |  |
| 5 | 33.97 | 3.8 | 1.49171 / 57.4 | element 3 |
| 6 | -16.67 | 0.9 | air |  |
| 7 | 235.48 | 13.5 | 1.5709 / 33.8 | prism, unfolded, element 4 |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 33 | 1.5709 / 33.8 | prism, unfolded, element 5 |
| 10 | -24.25 | 2 | air |  |
| 11 | 24.25 | 2.5 | 1.49171 / 57.4 | element 6 |
| 12 | -316.27 | 15 | air |  |
| 13 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.500000E-04 | 1.650000E-06 | -1.210000E-08 | 2.900000E-10 |
| 6 | 0 | 1.470000E-04 | -8.050000E-07 | -1.060000E-08 | 1.340000E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.58 |  | 0.022 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.03 |  | 0.022 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification of the table lies within 2.1 percent of the printed one. The light leaves with
  about -1 dioptre at both settings.
- The distance of the eye is not printed; 15 mm is assumed. No expected value depends on it.
- The printed space of 0.7 behind the last surface leads to a part that the table does not list;
  it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
