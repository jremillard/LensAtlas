# Direct-view finder, angular magnification 0.658

- lens: US9798121B2/example-4-finder
- source: US9798121B2
- example: Example 4, observation optical system, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view finder by Fujifilm from the patent "Finder and imaging apparatus": the eye looks
through it and sees the scene 0.658 times as large as without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d9 | d11 |
|---|---|---|
| 1 | 1.3556 | 1.4692 |
| 2 | 2.4587 | 0.3661 |
| 3 | 0.3265 | 2.4982 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5785 | 2.932 | 2.00272 / 19.32 |  |
| 2 | 20.9148 | 1.8765 | air |  |
| 3 | 148.0395 | 0.7 | 1.91082 / 35.25 |  |
| 4 | 14.0199 | 2.6344 | air |  |
| 5 | infinity | 7.5 | 1.5168 / 64.20 | plane plate |
| 6 | infinity | 7.5 | 1.5168 / 64.20 | plane plate |
| 7 | infinity | 0.1 | air |  |
| 8 | 477149.5261 | 0.7 | 1.92119 / 23.96 |  |
| 9 | 26.5687 | d9 | air |  |
| 10 | 26.9969 | 3.0611 | 1.883 / 40.76 |  |
| 11 | -26.3758 | d11 | air |  |
| 12 | -69.722 | 0.7 | 1.54072 / 47.23 |  |
| 13 | 124.758 | 13.15 | air |  |
| 14 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.658 |  | 0.0329 | printed | lens table in text.md |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -1 | 1/m | 0.1 | printed | lens table in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.658 |  | 0.0329 | printed | lens table in text.md |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | 2 | 1/m | 0.1 | printed | lens table in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.658 |  | 0.0329 | printed | lens table in text.md |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | -4 | 1/m | 0.1 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are the settings for the sight of the user.
- The two glass blocks are the half prism that mixes in the picture of a display; they are drawn
  straight.
- The stop is the pupil of the eye. The patent prints an apparent field of 30.7 degrees: the eye
  sees a circle this wide.
- Calculated, the light leaves with a convergence of -1 to -4 dioptres (1/m; negative: as from a
  picture in front of the eye) and the angular magnification is 0.678 to 0.688. One wrong radius
  would change that by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
