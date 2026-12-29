# Wide projector lens 11.65 mm, embodiment 2

- lens: US7119966B2/embodiment-2
- source: US7119966B2
- example: Embodiment 2, Lens Data (No. 2), in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.65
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
| 1 | 81.466 | 4 | 1.49180/57.2 | lens L11, asphere |
| 2 | 37.008 | 6.82 | air | asphere |
| 3 | 35.56 | 2.8 | 1.58913/61.3 | lens L12 |
| 4 | 16.235 | 9.53 | air |  |
| 5 | 456.823 | 2.4 | 1.58913/61.3 | lens L13 |
| 6 | 20.24 | 8.35 | air |  |
| 7 | 26.554 | 4.92 | 1.80610/33.3 | lens L14 |
| 8 | -180.497 | 6.11 | air |  |
| 9 | 60.757 | 1.8 | 1.58913/61.3 | lens L15 |
| 10 | 12.249 | 2.37 | air |  |
| 11 | 16.128 | 3.65 | 1.69895/30.1 | lens L16 |
| 12 | 48.223 | 1.72 | air |  |
| 13 | infinity | 2.78 | air | stop ST |
| 14 | -341.014 | 7.07 | 1.49700/81.6 | lens L21 |
| 15 | -18.761 | 1.89 | air |  |
| 16 | -19.52 | 1.9 | 1.84666/23.8 | lens L22 |
| 17 | 25.684 | 7.67 | 1.49700/81.6 | lens L23 |
| 18 | -21.689 | 0.25 | air |  |
| 19 | 60.515 | 6.22 | 1.49700/81.6 | lens L24 |
| 20 | -35.791 | 0.2 | air |  |
| 21 | 59.234 | 4.48 | 1.80518/25.5 | lens L25 |
| 22 | -101.758 | 3.5 | air |  |
| 23 | infinity | 26 | 1.51680/64.2 | filter FG1 |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 3 | 1.48749/70.4 | filter FG2 |
| 26 | infinity | 2.65 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.35775E-05 | -3.85714E-08 | 5.14722E-11 | -2.14256E-14 |
| 2 | 0 | 1.87132E-05 | -6.03735E-08 | 1.18156E-10 | -9.0021E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.65 | mm | 0.0466 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed overall length, 86.92 mm, is the distance from surface 1 to surface 22; the table
  gives 86.93.
- The last thickness is the printed one. For a far screen the image lies 0.2 mm nearer, so the table
  is for a screen at a real distance, which is not printed.
- The aspheric formula in the text has printing faults (a lost square and a plus sign); it is the
  usual one.
- The patent prints no F-number and no angle of view.
- The table was read by an AI from the text of the patent and traced before it was taken.
