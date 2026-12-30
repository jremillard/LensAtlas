# Zoom viewfinder, example 2, magnification 0.39 to 1.02

- lens: US5576779A/example-2
- source: US5576779A
- example: Numerical example 2, in text.md
- type: viewfinder
- elements: 7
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
- Stop: surface 18, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d6 |
|---|---|---|---|
| 1 | 0.39 | 29.8 | 2.97 |
| 2 | 1.02 | 11.35 | 43.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.73 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 16.38 | d2 | air |  |
| 3 | 89.78 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | -163.52 | 0.2 | air |  |
| 5 | 98.58 | 3 | 1.51633 / 64.1 | element 3 |
| 6 | -22.64 | d6 | air |  |
| 7 | 15.75 | 3.8 | 1.51633 / 64.1 | element 4 |
| 8 | 154.69 | 3 | air |  |
| 9 | infinity | 11 | 1.5709 / 33.8 | prism, unfolded |
| 10 | infinity | 3 | 1.49171 / 57.4 | element 5 |
| 11 | -18.287 | 4.73 | air |  |
| 12 | infinity | 25 | 1.5709 / 33.8 | prism, unfolded |
| 13 | infinity | 2.51 | air |  |
| 14 | infinity | 2.5 | 1.49171 / 57.4 | element 6 |
| 15 | -23.505 | 0.5 | air |  |
| 16 | 18.159 | 2.5 | 1.49171 / 57.4 | element 7 |
| 17 | infinity | 15 | air |  |
| 18 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | 5.110000E-04 | -3.300000E-06 |
| 16 | 0 | -3.300000E-05 | 5.000000E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.39 |  | 0.022 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.02 |  | 0.022 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification of the table lies within 2.1 percent of the printed one. The light leaves with
  about -1 dioptre at both settings.
- The distance of the eye is not printed; 15 mm is assumed. No expected value depends on it.
- Indices 7, 8 and 9 stand one line too low in the print (7 at R13, 8 at R15). They belong to R12
  and R14, as in example 3, which has the same eyepiece side: R12 to R13 is the 25 mm prism, and
  so on. As printed, air and glass would be exchanged.
- The table was read by an AI from the text of the patent and traced before it was taken.
