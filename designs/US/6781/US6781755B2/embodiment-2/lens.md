# Telescope, 9 elements, angular magnification 10

- lens: US6781755B2/embodiment-2
- source: US6781755B2
- example: Embodiment 2 in text.md
- type: telescope
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope by PENTAX Corporation from the patent "Viewing optical system with an image-blur
correcting optical system". It has 9 elements, one surface is aspheric. The angular magnification is
10.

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
| 1 | 61.853 | 7.81 | 1.51633 / 64.1 | element 1 |
| 2 | 1794.447 | 0.5 | air |  |
| 3 | 76.02 | 3.8 | 1.51633 / 64.1 | element 2 |
| 4 | 95.094 | 22.86 | air |  |
| 5 | -226.765 | 6.87 | 1.6668 / 33 | element 3 |
| 6 | 48.596 | 28 | air |  |
| 7 | 86.364 | 4.6 | 1.7725 / 49.6 | element 4 |
| 8 | -910.808 | 50.21 | air |  |
| 9 | infinity | 44.5 | 1.56883 / 56.3 | element 5 |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 40.5 | 1.56883 / 56.3 | element 6 |
| 12 | infinity | 39.25 | air |  |
| 13 | 39 | 4.5 | 1.49176 / 57.4 | element 7, asphere |
| 14 | -53 | 1.5 | air |  |
| 15 | 22 | 7.5 | 1.58913 / 61.2 | element 8 |
| 16 | -16.5 | 1.7 | 1.74077 / 27.8 | element 9 |
| 17 | -42 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 13 | -16 | -2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 10 |  | 0.1817 | printed | Embodiment 2 in text.md |
| f_obj | focal length of the objective, surfaces 1 to 8 | printed as the refractive power 1/187.459 | 187.459 | mm | 0.3 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Binocular 10 x 50 with a moving lens against hand shake. The two thick blocks of glass are the
  prisms that turn the image, unfolded. The front lens is 50 mm wide.
- With the printed numbers the light leaves with -1.1 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
