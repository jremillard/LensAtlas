# Laser scanner with one lens behind the mirror, with a cylinder lens, scan angle 25 degrees to each side, table 11

- lens: US4926195A/table-11
- source: US4926195A
- example: Table 11, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, cylinder, toroid, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25
- wavelength_um: 0.78
- reading: AI

## Description

A laser scanner by Konica for a printer. A lens in front of the turning mirror focuses the laser on
the drum. Behind the mirror stands one thin plastic lens. Its last face is aspheric and flattens the
picture along the scan line. Its first face is strongly curved across the line and brings the beam
to a spot in that direction too, so small wobbles of the mirror matter less.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm. The Abbe numbers are placeholders, the patent prints none.
- Where a surface has two radii, y: is the one in the drawing plane (y-z) and x: the one across it
  (x-z).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The mirror behind the first lenses turns the beam. The light path is listed straight, for the beam
  in the middle of the scan line. For another place on the line, turn the beam by the scan angle
  about the center of the mirror surface; what comes before the mirror stays in place.
- y runs along the scan line and x across it.
- Toroid: the first radius is in the YZ plane, along the scan line. The curve with this radius is
  swept across it with the second radius; the patent calls this a modified cylinder surface.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 3.8.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | cylinder | y: infinity, x: 27.54 | 4 | 1.51072 / 60 | cylinder lens |
| 2 | sphere | infinity | 0.9 | air |  |
| 3 | sphere | 142.4 | 4 | 1.51072 / 60 |  |
| 4 | sphere | infinity | 40 | air |  |
| 5 | sphere | infinity | 50 | air | turning mirror (polygon), stop, unfolded |
| 6 | toroid | y: -90, x: 24.35 | 5 | 1.48595 / 55 | correction element, asphere |
| 7 | sphere | -100 | 206.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.05977E-07 | 1.07953E-10 | -2.36044E-13 | 1.58337E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| last_face | focal length of the last face alone |  | 205.78 | mm | 0.823 | printed | f of the ratio L/f below Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A10 of the last surface is printed as -0.158337 x 10^-15. With it the focus moves by 50
  mm at the end of the scan line; with a plus sign it stays within 3 mm, so the plus sign is used.
- The printed beam size is the one along the scan line. Across it the beam is 1.56 mm wide.
- The radius across the line is printed without a sign, and the text calls the face concave. The
  plus sign puts the focus across the line near the drum; the minus sign gives no focus there.
- The table was read by an AI from the text of the patent and traced before it was taken.
