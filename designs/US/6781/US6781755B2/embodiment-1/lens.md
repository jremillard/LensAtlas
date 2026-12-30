# Telescope, 10 elements, angular magnification 10

- lens: US6781755B2/embodiment-1
- source: US6781755B2
- example: Embodiment 1 in text.md
- type: telescope
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope by PENTAX Corporation from the patent "Viewing optical system with an image-blur
correcting optical system". It has 10 elements, one surface is aspheric. The angular magnification
is 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 2.5 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.243 | 6.41 | 1.51633 / 64.1 | element 1 |
| 2 | 294.705 | 0.5 | air |  |
| 3 | 79.914 | 4.4 | 1.51633 / 64.1 | element 2 |
| 4 | 139.868 | 25.73 | air |  |
| 5 | -574.849 | 3 | 1.6398 / 34.5 | element 3 |
| 6 | 26.388 | 5.3 | 1.72342 / 38 | element 4 |
| 7 | 40.836 | 28 | air |  |
| 8 | 82.944 | 4.6 | 1.7725 / 49.6 | element 5 |
| 9 | -1395.276 | 50 | air |  |
| 10 | infinity | 44.5 | 1.56883 / 56.3 | element 6 |
| 11 | infinity | 2 | air |  |
| 12 | infinity | 40.5 | 1.56883 / 56.3 | element 7 |
| 13 | infinity | 38.35 | air |  |
| 14 | 39 | 4.5 | 1.49176 / 57.4 | element 8, asphere |
| 15 | -53 | 1.5 | air |  |
| 16 | 22 | 7.5 | 1.58913 / 61.2 | element 9 |
| 17 | -16.5 | 1.7 | 1.74077 / 27.8 | element 10 |
| 18 | -42 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 14 | -16 | -2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 10 |  | 0.1761 | printed | Embodiment 1 in text.md |
| f_obj | focal length of the objective, surfaces 1 to 9 | printed as the refractive power 1/187.459 | 187.459 | mm | 0.3 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Binocular 10 x 50 with a moving lens against hand shake. The two thick blocks of glass are the
  prisms that turn the image, unfolded. The front lens is 50 mm wide.
- With the printed numbers the light leaves with -1.1 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
