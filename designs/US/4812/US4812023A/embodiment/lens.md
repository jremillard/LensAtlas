# Zoom viewfinder with a measuring frame, angular magnification 0.50 to 0.88

- lens: US4812023A/embodiment
- source: US4812023A
- example: Preferred embodiment, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom finder by Olympus for a camera with autofocus. A half mirror on surface 2 shows the eye a
frame that marks the place where the distance is measured. The frame grows with the picture. Only
the way of the light from the scene is in the table here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d5 | d9 |
|---|---|---|
| 1 | 21.006 | 1.033 |
| 2 | 6.397 | 16.433 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.6968 / 55.5 |  |
| 2 | 26.338 | 7.9 | air |  |
| 3 | -119.226 | 1.1 | 1.5 / 57.5 |  |
| 4 | 52.996 | 1.16 | air | asphere |
| 5 | infinity | d5 | air | measuring frame on a film |
| 6 | 70.851 | 3.82 | 1.7725 / 49.6 |  |
| 7 | -70.731 | 12.81 | air |  |
| 8 | 39.115 | 3 | 1.7725 / 49.6 |  |
| 9 | -206.024 | d9 | air |  |
| 10 | -88.286 | 1 | 1.5 / 57.5 |  |
| 11 | 28.63 | 1.58 | air |  |
| 12 | -101.085 | 1.01 | 1.51633 / 64.1 |  |
| 13 | infinity | 15 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -0.9991 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The angular magnifications are not printed; the table gives 0.501 and 0.878.
- The light leaves with -0.4 dioptres in both positions, which proves the table.
- The Abbe number of the first lens is printed as 5.55. 55.5 is taken, the one of the glass LaK14
  with the index 1.6968.
- "Coefficient of cone" P = 0.0009 is taken as 1 + K, as usual at Olympus. With K = 0.0009 the
  picture would be almost the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
