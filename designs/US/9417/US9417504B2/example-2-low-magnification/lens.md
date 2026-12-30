# Direct-view finder, low magnification, angular magnification 0.38

- lens: US9417504B2/example-2-low-magnification
- source: US9417504B2
- example: Example 2, lowest magnification, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view finder, low magnification by Fujifilm from the patent "Variable magnification finder
and imaging apparatus": the eye looks through it and sees the scene 0.38 times as large as without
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
- Stop: surface 9.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Half field: 37.69 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.5766 | 0.75 | 1.7859 / 44.20 |  |
| 2 | 9.1253 | 1.87 | air |  |
| 3 | 31.6218 | 1.2 | 1.80348 / 40.45 |  |
| 4 | 13.5574 | 6.05 | air | asphere |
| 5 | infinity | 11 | 1.7859 / 44.20 | plane plate |
| 6 | infinity | 0.82 | air |  |
| 7 | 25.3462 | 2.14 | 1.744 / 44.78 |  |
| 8 | -62.4797 | 16 | air |  |
| 9 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.986124 | 1.806365E-05 | 3.725273E-07 | -2.307033E-08 | 7.903359E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.38 |  | 0.019 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The finder has two magnifications: for the low one, given here, the positive front lens is swung
  out. The patent counts the surfaces from 3 here. The glass block is a half prism that mixes in a
  bright frame; it is drawn straight.
- The stop is the pupil of the eye.
- Calculated, the light leaves with a convergence of -1.42 dioptres (1/m; negative: as from a
  picture in front of the eye) and the angular magnification is 0.365. One wrong radius would change
  that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
