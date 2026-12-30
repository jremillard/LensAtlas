# Zoom viewfinder with a real picture, angular magnification 0.40 to 0.84

- lens: US6044229A/embodiment-1
- source: US6044229A
- example: First embodiment, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 24.42 to 10.6
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a compact camera with a zoom lens. The objective makes a small picture
inside the camera, two prisms turn it upright and the eyepiece shows it to the eye. The prisms are
listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 16.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.4 | 24.42 | 5.58 | 0.83 |
| 2 | 0.61 | 14.56 | 2.65 | 3.11 |
| 3 | 0.84 | 10.6 | 1.12 | 5.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.096 | 1 | 1.58423 / 30.49 |  |
| 2 | 10.255 | d2 | air |  |
| 3 | 5.321 | 3.15 | 1.52542 / 55.78 | asphere |
| 4 | -6.309 | d4 | air | asphere |
| 5 | 12.292 | 1 | 1.58423 / 30.49 | asphere |
| 6 | 6.261 | 1.25 | air | asphere |
| 7 | infinity | 12 | 1.52542 / 55.78 |  |
| 8 | infinity | 0.58 | air |  |
| 9 | infinity | 0.55 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.55 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | 9.163 | 27.25 | 1.52542 / 55.78 |  |
| 13 | infinity | 1 | air |  |
| 14 | 18.455 | 2 | 1.49241 / 57.66 | asphere |
| 15 | -19.749 | 15.5 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.087 | -8.62068E-04 | 5.42957E-05 | -5.6086E-08 | 3.21303E-07 |
| 4 | 0 | 1.53834E-03 | 7.64871E-05 | 7.13036E-07 | 6.65118E-07 |
| 5 | 0 | -4.60122E-03 | 1.81806E-04 | -3.74936E-06 | 0 |
| 6 | 0 | -5.5283E-03 | 2.73967E-04 | -5.66016E-06 | 0 |
| 14 | 0 | -1.07557E-04 | 6.64482E-07 | -1.63602E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.01 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.61 |  | 0.0152 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.84 |  | 0.021 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. 3000 mm is taken, the usual one; with it the light leaves with
  -0.5, -0.5, -0.5 dioptres in the three zoom positions.
- Surfaces 9 to 11 are the two glass plates of the liquid crystal display that shows the field
  frame.
- The table was read by an AI from the text of the patent and traced before it was taken.
