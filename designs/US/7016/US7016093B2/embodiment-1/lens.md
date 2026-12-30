# Laser scanning lens, 3 elements

- lens: US7016093B2/embodiment-1
- source: US7016093B2
- example: Embodiment 1, Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 43
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh Printing Systems, made of three lenses. The table runs
from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 40.3 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73 | 6.1 | 1.649 |  |
| 2 | -100 | 16.3 | air |  |
| 3 | -183.7 | 15.9 | 1.758 |  |
| 4 | -116.1 | 4.9 | air |  |
| 5 | infinity | 25 | 1.758 |  |
| 6 | -250 | 264.5 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus_40deg | focus along the scan line, distance from surface 6 along the axis | scan angle 40 degrees | 264.5 | mm | 3 | printed | distance to the drum, Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The radius of surface 6 is printed as -200. With it the focus lies 42 mm in front of the drum and
  the scan is uneven by 3 %. With -250 the focus lies within 4 mm of the drum at all angles and the
  scan is even within 1 %. No other single digit does that, so -250 is taken.
- The patent names neither the wavelength of the light nor that of the refractive indices. 780 nm, a
  usual laser of such devices, and the d line are assumed.
- The largest scan angle is printed as 0.75 rad, 43 degrees.
- Only one radius is printed for each surface. A lens for this use mostly has a stronger curve
  across the scan line; the patent does not say so in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
