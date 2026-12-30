# Viewfinder, 8 elements, angular magnification 0.475

- lens: US5052791A/embodiment-1-wide
- source: US5052791A
- example: Embodiment 1, wide position in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Variable magnification viewfinder optical
system with variable magnification based on polarization". It has 8 elements with spherical surfaces
only. The angular magnification is 0.475.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.5 | element 1 |
| 2 | infinity | 1 | air |  |
| 3 | 26.6662 | 1 | 1.51633 | element 2 |
| 4 | -29.7573 | 0.001 | 1.5 | element 3 |
| 5 | 29.7573 | 1 | 1.51633 | element 4 |
| 6 | -26.6662 | 12.77 | air |  |
| 7 | infinity | 75 | 1.51633 | element 5 |
| 8 | infinity | 12.77 | air |  |
| 9 | 39.8927 | 1 | 1.51633 | element 6 |
| 10 | -60.028 | 0.01 | 1.7 | element 7 |
| 11 | 60.028 | 1 | 1.51633 | element 8 |
| 12 | -43.2329 | 15 | air |  |
| 13 | infinity | 0 | air | pupil of the eye, stop |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.47517 |  | 0.0192 | printed | Embodiment 1, wide position in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma` (calculated 0.4926). The
  dioptres agree, so the table itself is sound.
- The finder changes its magnification without moving parts: polarized light meets liquid crystal
  lenses of one or the other index. This file is the wide position, with the indices 1.5 and 1.7;
  the other position is in its own folder.
- The index of the polarizing plate is not printed; 1.5 is used. The plate is flat in parallel light
  and changes nothing.
- The patent prints "Dioptric power: -1 diopter".
- With the printed numbers the light leaves with -0.99 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
