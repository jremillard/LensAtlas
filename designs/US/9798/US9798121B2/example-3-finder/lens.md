# Direct-view finder, angular magnification 0.302

- lens: US9798121B2/example-3-finder
- source: US9798121B2
- example: Example 3, observation optical system, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view finder by Fujifilm from the patent "Finder and imaging apparatus": the eye looks
through it and sees the scene 0.302 times as large as without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d13 | d15 |
|---|---|---|
| 1 | 1.8751 | 2.1412 |
| 2 | 3.1604 | 0.8559 |
| 3 | 0.7301 | 3.2863 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.0188 | 0.9 | 2.001 / 29.13 |  |
| 2 | 13.14 | 3.7669 | air |  |
| 3 | 39.9797 | 0.75 | 1.881 / 40.14 |  |
| 4 | 17.6349 | 2.505 | air |  |
| 5 | 131.4932 | 2.9329 | 1.95906 / 17.47 |  |
| 6 | -34.9003 | 0.1 | air |  |
| 7 | 136.686 | 0.7 | 1.883 / 40.76 |  |
| 8 | 14.2946 | 3.969 | air |  |
| 9 | infinity | 7.5 | 1.5168 / 64.20 | plane plate |
| 10 | infinity | 7.5 | 1.5168 / 64.20 | plane plate |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.7 | 2.001 / 29.13 |  |
| 13 | 37.9841 | d13 | air |  |
| 14 | 29.4408 | 4.2222 | 1.83481 / 42.72 |  |
| 15 | -20.3689 | d15 | air |  |
| 16 | -18.1947 | 0.7 | 1.68893 / 31.07 |  |
| 17 | -34.0388 | 13.15 | air |  |
| 18 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.302 |  | 0.0151 | printed | lens table in text.md |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.1 | printed | lens table in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.302 |  | 0.0151 | printed | lens table in text.md |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | 2 | 1/m | 0.1 | printed | lens table in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.302 |  | 0.0151 | printed | lens table in text.md |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | -4 | 1/m | 0.1 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are the settings for the sight of the user.
- The two glass blocks are the half prism that mixes in the picture of a display; they are drawn
  straight.
- The stop is the pupil of the eye. The patent prints an apparent field of 31.2 degrees: the eye
  sees a circle this wide.
- Calculated, the light leaves with a convergence of -1 to -4 dioptres (1/m; negative: as from a
  picture in front of the eye) and the angular magnification is 0.308 to 0.315. One wrong radius
  would change that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
