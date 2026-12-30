# Two-element f-theta scan lens with toric faces, embodiment 24

- lens: US5015050A/embodiment-24
- source: US5015050A
- example: Embodiment 24, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31.7
- wavelength_um: 0.78
- reading: AI

## Description

A lens by Ricoh for a laser printer or copier. A turning mirror with several faces sweeps the laser
beam, and the two lenses focus it on a straight line and make the spot move evenly. Some faces are
bent differently along and across the line, which keeps the spot small over the whole line and hides
small wobbles of the mirror. The table is scaled to a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which color the refractive index holds. It is taken as the index for
  the laser light, and 780 nm is a guess.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12.025 | air | stop, turning mirror (polygon) |
| 2 | sphere | infinity | 6.012 | 1.74405 |  |
| 3 | toroid | y: 195.345, x: 1.864 | 16.691 | air |  |
| 4 | cylinder | y: infinity, x: -127.464 | 9.62 | 1.70217 |  |
| 5 | toroid | y: -55.176, x: -13.194 | 108.509 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 100 | mm | 0.4 | printed | line above the table of embodiment 24 |
| across_f | focal length across the scan line |  | 10.085 | mm | 0.04 | printed | line above the table of embodiment 24 |
| across_m | magnification across the scan line | line focus on the turning mirror | -0.603 |  | 0.0024 | printed | line above the table of embodiment 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon), drawn unfolded as a flat stop. The printed distance
  from it to the lens is 12.025 mm.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. In that plane the lens forms
  an image of the mirror, so small wobbles of the mirror do no harm.
- Printed: the incoming beam meets the mirror at 54 degrees to the lens axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
