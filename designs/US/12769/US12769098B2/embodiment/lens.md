# Small wide projection lens with prism, 3.5 mm

- lens: US12769098B2/embodiment
- source: US12769098B2
- example: Tables 1 and 2 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Small lens for a pocket projector or a projector in a device, with a stop between its two groups.
Seven lenses; a prism with a tilting plate folds the light in front of the display. By Goertek
Optical Technology Co., Ltd, from the patent "Projection lens group and projection device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Field: not given in the text. The beams were traced up to 34 degrees half field.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.35 | 1.53 | 1.531 / 55.9 | element 1, asphere |
| 2 | 5.236 | 6.21 | air | asphere |
| 3 | -90.89 | 1.2 | 1.497 / 81.595 | element 2 |
| 4 | 6.522 | 6 | air |  |
| 5 | 12.22 | 3.39 | 1.74 / 26.8 | element 3 |
| 6 | -233.8 | 3.56 | air |  |
| 7 | infinity | 3.22 | air | stop |
| 8 | 62.2 | 3.66 | 1.52 / 81.3 | element 4 |
| 9 | -4.98 | 0.991 | 1.86 / 28.7 | cemented, element 5 |
| 10 | -17.89 | 0.1856 | air |  |
| 11 | -58.77 | 2.89 | 1.52 / 81.3 | element 6 |
| 12 | -8.89 | 0.198 | air |  |
| 13 | 17 | 2.569 | 1.5 / 82.5 | element 7, asphere |
| 14 | -14.157 | 1.698 | air | asphere |
| 15 | infinity | 10 | 1.622 / 56.722 | prism |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.7 | 1.51 / 63.364 | protective glass |
| 18 | infinity | 0.6193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.815 | 2.08E-06 | -5E-10 | 2.04E-13 |
| 2 | -0.765 | 3.24E-06 | 1.03E-06 | 2.05E-09 |
| 13 | -8.07 | -6.01E-05 | 5.43E-06 | -1.06E-08 |
| 14 | -3.52 | -1.45E-05 | 5.02E-08 | -1.88E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of the lens group in front of the stop (surfaces 1 to 6) | object at infinity | -43.5 | mm | 3.5 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 of surface 13 is printed -6.01E-04 and taken as -6.01E-05. As printed all
  beams are blurred by 0.13 mm at f/2. With one power of ten less they meet within 0.01 mm over the
  whole field.
- The patent prints no focal length of the whole lens. The text gives the range -47 to -40 mm for
  the front group; the table gives -43.28. The range of 120 to 128 mm for the group behind the stop
  does not follow: its lenses alone have 9.3 mm.
- The distance to the display is printed 0.303. The calculated focus, 0.62, is used here. The
  surface numbers jump from 14 to 24; the tilting plate that the text describes in front of the
  prism is not in the table, which can explain the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
