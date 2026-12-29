# Wide projector lens 11.61 mm, embodiment 1

- lens: US7119966B2/embodiment-1
- source: US7119966B2
- example: Embodiment 1, Lens Data (No. 1), in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.61
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for a projector. The first lens is a plastic asphere that bends the light only a little,
so warming up does little harm. The light at the panel runs parallel to the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.21 | 4 | 1.49180/57.2 | lens L11, asphere |
| 2 | 49.914 | 5.39 | air | asphere |
| 3 | 42.878 | 2.8 | 1.58913/61.3 | lens L12 |
| 4 | 15.318 | 10.42 | air |  |
| 5 | -70.231 | 2.4 | 1.48749/70.4 | lens L13 |
| 6 | 18.492 | 2.06 | air |  |
| 7 | 20.437 | 5.45 | 1.74950/35.0 | lens L14 |
| 8 | -4480.022 | 4.84 | air |  |
| 9 | 22.762 | 1.8 | 1.58913/61.3 | lens L15 |
| 10 | 11.259 | 2.84 | air |  |
| 11 | 16.79 | 2.74 | 1.78472/25.7 | lens L16 |
| 12 | 41.647 | 4.06 | air |  |
| 13 | infinity | 0.44 | air | stop ST |
| 14 | -108.605 | 10 | 1.48749/70.4 | lens L21 |
| 15 | -15.904 | 1.72 | air |  |
| 16 | -18.371 | 1.9 | 1.84666/23.8 | lens L22 |
| 17 | 24.354 | 7.77 | 1.49700/81.6 | lens L23 |
| 18 | -20.843 | 0.25 | air |  |
| 19 | 53.385 | 6.46 | 1.49700/81.6 | lens L24 |
| 20 | -36.713 | 0.2 | air |  |
| 21 | 64.207 | 4.38 | 1.84666/23.8 | lens L25 |
| 22 | -103.247 | 3.5 | air |  |
| 23 | infinity | 26 | 1.51680/64.2 | filter FG1 |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 3 | 1.48749/70.4 | filter FG2 |
| 26 | infinity | 2.67 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.35775E-05 | -3.85714E-08 | 5.14722E-11 | -2.14256E-14 |
| 2 | 0 | 1.87132E-05 | -6.03735E-08 | 1.18156E-10 | -9.0021E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.61 | mm | 0.0464 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed overall length, 81.92 mm, is the distance from surface 1 to surface 22; the table
  gives 81.92.
- The last thickness is the printed one. For a far screen the image lies 0.2 mm nearer, so the table
  is for a screen at a real distance, which is not printed.
- The aspheric formula in the text has printing faults (a lost square and a plus sign); it is the
  usual one.
- The patent prints no F-number and no angle of view.
- The table was read by an AI from the text of the patent and traced before it was taken.
