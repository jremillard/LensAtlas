# Zoom viewfinder, angular magnification 0.469 to 1.249

- lens: US5847881A/embodiment-1
- source: US5847881A
- example: Table 1 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha: the eye looks through it and sees the
scene 0.469 to 1.249 times as large as without it. The patent's title is "Real image finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 0.469 | 1.92 | 14.73 | 17.7 |
| 2 | 1.249 | 6.35 | 5.5 | 22.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49176 / 57.4 | element 1 |
| 2 | infinity | 1.4 | air |  |
| 3 | 17.823 | 2.35 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -22.743 | d4 | air |  |
| 5 | -6.927 | 1.2 | 1.49176 / 57.4 | element 3, asphere |
| 6 | 7.679 | d6 | air |  |
| 7 | 13.66 | 1.8 | 1.49176 / 57.4 | element 4, asphere |
| 8 | -9.951 | d8 | air |  |
| 9 | 8.565 | 1.48 | 1.49176 / 57.4 | element 5 |
| 10 | 19.906 | 1.2 | air |  |
| 11 | infinity | 0.8 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 2.08 | air |  |
| 13 | infinity | 1 | 1.49176 / 57.4 | element 7 |
| 14 | infinity | 1.5 | air |  |
| 15 | infinity | 17.3 | 1.5258 / 52.1 | element 8 |
| 16 | infinity | 3.4 | air |  |
| 17 | 24.15 | 2.4 | 1.49176 / 57.4 | element 9, asphere |
| 18 | -16.938 | 1.6 | air |  |
| 19 | infinity | 1.5 | 1.49176 / 57.4 | element 10 |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -4.6567E-05 | -1.2391E-06 |
| 5 | 0.4649 | 1.4538E-03 | 2.0589E-06 |
| 7 | 0 | -3.8047E-04 | 4.66961E-06 |
| 17 | 0 | -1.0752E-04 | 3.9872E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the first image from surface 12 | position 1, paraxial | 0 | mm | 0.3 | printed | the image is formed on the surface 16 of the drawings, text.md |
| image_2 | distance of the first image from surface 12 | position 2, paraxial | 0 | mm | 0.3 | printed | the image is formed on the surface 16 of the drawings, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the object is not printed. 3000 mm is taken because the light then leaves
  with -1.00 dioptres at both positions.
- The patent prints no magnification. The values of the table are calculated.
- Two aspheric terms have a stray space in the text ("0.46696 1" and "0.3987 2"); they are read as
  0.466961 and 0.39872.
- The light leaves with -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the eye)
  at the two positions. One wrong radius would change that by much more, so it checks the whole
  table.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by an AI from the text of the patent and traced before it was taken.
