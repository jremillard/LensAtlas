# Viewfinder, 7 elements, angular magnification 0.779

- lens: US5052791A/embodiment-2-tele
- source: US5052791A
- example: Embodiment 2, tele position in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Variable magnification viewfinder optical
system with variable magnification based on polarization". It has 7 elements with spherical surfaces
only. The angular magnification is 0.779.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.5 | element 1 |
| 2 | infinity | 1 | air |  |
| 3 | -29.5273 | 0.5 | 1.51633 | element 2 |
| 4 | 12.7584 | 2 | 1.65835 | element 3 |
| 5 | -12.7584 | 0.5 | 1.51633 | element 4 |
| 6 | 29.5273 | 20 | air |  |
| 7 | 54.8589 | 2 | 1.51633 | element 5 |
| 8 | -29.6233 | 0.5 | 1.65835 | element 6 |
| 9 | 29.6233 | 2 | 1.51633 | element 7 |
| 10 | -56.947 | 15 | air |  |
| 11 | infinity | 0 | air | pupil of the eye, stop |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.77873 |  | 0.0138 | printed | Embodiment 2, tele position in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `gamma` (calculated 0.7662). The
  dioptres agree, so the table itself is sound.
- The finder changes its magnification without moving parts: polarized light meets calcite lenses of
  one or the other index. This file is the tele position, with the indices 1.65835 and 1.65835; the
  other position is in its own folder.
- The index of the polarizing plate is not printed; 1.5 is used. The plate is flat in parallel light
  and changes nothing.
- The patent prints "Dioptric power: -1 diopter".
- r_6 is printed as 22.5273. With 29.5273 (the mirror image of r_3 = -29.5273) the powers of the
  text come out exactly: -0.03967 for the objective, 0.02050 for the eyepiece, and the light leaves
  with -0.99 dioptres in both positions. 29.5273 is used.
- With the printed numbers the light leaves with -0.99 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
