# Direct-view finder, high magnification, angular magnification 0.63

- lens: US9417504B2/example-3-high-magnification
- source: US9417504B2
- example: Example 3, highest magnification, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view finder, high magnification by Fujifilm from the patent "Variable magnification finder
and imaging apparatus": the eye looks through it and sees the scene 0.63 times as large as without
it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Half field: 23.4 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6275 | 2.74 | 1.83481 / 42.73 |  |
| 2 | 36.3486 | 2.44 | air |  |
| 3 | 39.0424 | 0.75 | 1.7859 / 44.20 |  |
| 4 | 9.0654 | 2.79 | air |  |
| 5 | -88.7701 | 1.31 | 1.80348 / 40.45 |  |
| 6 | 36.7117 | 2.22 | air | asphere |
| 7 | infinity | 11 | 1.7859 / 44.20 | plane plate |
| 8 | infinity | 0.82 | air |  |
| 9 | 38.5025 | 2.14 | 1.744 / 44.78 |  |
| 10 | -38.4095 | 16 | air |  |
| 11 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -3.720061 | -5.873584E-05 | 1.207189E-06 | -2.029732E-08 | 6.990193E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.63 |  | 0.0315 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The finder has two magnifications: for the high one, given here, a positive lens is swung in front
  and the negative group moves back. The glass block is a half prism that mixes in a bright frame;
  it is drawn straight.
- The stop is the pupil of the eye.
- Calculated, the light leaves with a convergence of -1.29 dioptres (1/m; negative: as from a
  picture in front of the eye) and the angular magnification is 0.609. One wrong radius would change
  that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
