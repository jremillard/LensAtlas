# F-theta scan lens with a toroid lens set off the axis, only the toric face shifted

- lens: US5189546A/embodiment-2
- source: US5189546A
- example: Second embodiment, Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid, decentered
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

A scan lens by Asahi for a laser printer. The place where the turning mirror reflects the beam moves
while the mirror turns, and not in the same way on both sides. This makes the focus across the scan
line uneven. The lens cures it in a simple way: a toroid lens near the drum is set 2.5 mm off the
axis. Only the toric face of the second group is shifted by 2.5 mm along the scan line; the last
face is centered.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- A coordinate break moves the axes for everything after it.
- The patent does not say for which color the refractive index holds. It is taken as the index for
  the laser light, and 780 nm is a guess.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).
  The toroid is the curve of the plane of the scan line turned about an axis parallel to this line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 50.464 | air | stop, turning mirror (polygon) |
| 2 | even asphere | 707.012 | 10 | 1.48479 | asphere |
| 3 | sphere | -176.584 | 2 | air |  |
| 4 | sphere | -330.098 | 13 | 1.48479 |  |
| 5 | sphere | -99.574 | 67.045 | air |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | toroid | y: -688.706, x: 22.42 | 0 | 1.48479 |  |
| 8 | coordinate break |  | 5 |  |  |
| 9 | sphere | -685.653 | 74.782 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.1652 | -1.49935E-07 | 2.28076E-11 | -2.25751E-15 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.5 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 2.5 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | along the scan line | 74.782 | mm | 0.3 | printed | table 1 |
| across_im | image distance across the scan line | line focus 15.211 mm in front of surface 1 of the patent | 74.782 | mm | 1 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror, drawn unfolded as a flat stop, at the printed place of the
  entrance pupil.
- Across the scan line the beam comes from a line focus. The patent puts it 35.253 mm nearer to the
  drum than the mirror, so 15.211 mm in front of the first lens face. The table then gives an image
  74.06 mm behind the last face; the drum is at 74.782 mm.
- Printed: shift of -2.50 mm along the scan line. The side on which the light source stands is only
  in the figures.
- Check: at 20 and 40 degrees the spot lands at 52.31 and 104.72 mm, exactly twice as far. So the
  aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
