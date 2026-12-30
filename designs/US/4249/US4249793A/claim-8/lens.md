# Zoom binoculars, 6 to 12 times, 3 mm exit pupil

- lens: US4249793A/claim-8
- source: US4249793A
- example: Table in claim 8, in text.md
- type: telescope
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of zoom binoculars, by Nippon Kogaku (Nikon). The zoom is in the objective, not
in the eyepiece as usual: a weak negative lens moves behind the front lenses, and a positive group
behind the prisms moves with it and keeps the picture in the field stop. From the patent "Erect type
zoom telescopic optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | entrance pupil diameter | d4 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6 | 5 | 18 | 23.376 | 22.056 | 31.147 |
| 2 | 12 | 2.5 | 36 | 43.404 | 30.806 | 2.552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.5 | 8 | 1.51680 / 64.2 |  |
| 2 | -60.5 | 1.6 | air |  |
| 3 | -58 | 2 | 1.74950 / 35.1 |  |
| 4 | -157.731 | d4 | air |  |
| 5 | -120 | 2 | 1.51680 / 64.2 |  |
| 6 | 153.577 | d6 | air |  |
| 7 | infinity | 29.66 | 1.56883 / 56.0 |  |
| 8 | infinity | 0.4 | air |  |
| 9 | infinity | 46.96 | 1.56883 / 56.0 |  |
| 10 | infinity | 14.989 | air |  |
| 11 | 49.016 | 5.5 | 1.60311 / 60.7 |  |
| 12 | -25 | 1.5 | 1.75520 / 27.5 |  |
| 13 | -53.2 | d13 | air |  |
| 14 | infinity | 4.3 | air | field stop |
| 15 | -29.5 | 1.5 | 1.80518 / 25.5 |  |
| 16 | 17.4 | 8.5 | 1.62041 / 60.3 |  |
| 17 | -20.2 | 0.2 | air |  |
| 18 | 50 | 6 | 1.62041 / 60.3 |  |
| 19 | -17.4 | 1.5 | 1.80518 / 25.5 |  |
| 20 | -50 | 0.2 | air |  |
| 21 | 16.6 | 4.5 | 1.71300 / 53.9 |  |
| 22 | 200 | 12.3 | air |  |
| 23 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles | 6 |  | 0.06 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 12 |  | 0.12 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent prints an exit pupil of 3.0 mm. The entrance pupil is that times the
  magnification.
- Field: the patent prints the full real field, 10 to 5 degrees, and an apparent field of 60
  degrees.
- The field stop is 4.3 mm in front of surface r14, as printed. It has a row of its own here, so the
  space d13 of the patent is d13 of the table plus 4.3 mm.
- The light leaves with a convergence of -1.13 dioptres (1/m) at 6 times and -0.28 at 12 times,
  negative as from an object in front of the eye. The patent does not say what it should be. The sum
  of the three changing spaces also differs by 0.18 mm between the two positions, which is the same
  difference.
- The prisms are listed as two plane blocks of glass, so the light path is drawn straight.
- Stop: the text puts stops at the front, the back and the inner faces of the moving prism; they
  keep the exit pupil at 3.0 mm. The front face is taken: its image lies 13.2 to 13.4 mm behind
  the last lens (calculated), close to the printed eye relief of 12.3 mm, the faces behind it lie
  farther off.
- The table was read by an AI from the text of the patent and traced before it was taken.
