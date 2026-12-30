# Two-element f-theta scan lens with toric faces, embodiment 9

- lens: US5015050A/embodiment-9
- source: US5015050A
- example: Embodiment 9, in text.md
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
| 1 | sphere | infinity | 5.411 | air | stop, turning mirror (polygon) |
| 2 | toroid | y: -113.348, x: -5.531 | 4.209 | 1.71221 |  |
| 3 | cylinder | y: infinity, x: -12.025 | 13.468 | air |  |
| 4 | cylinder | y: infinity, x: -32.83 | 6.012 | 1.67500 |  |
| 5 | toroid | y: -46.536, x: -10.841 | 112.2607 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 100 | mm | 0.4 | printed | line above the table of embodiment 9 |
| across_f | focal length across the scan line |  | 18.803 | mm | 0.075 | printed | line above the table of embodiment 9 |
| across_m | magnification across the scan line | line focus on the turning mirror | -3.691 |  | 0.0148 | printed | line above the table of embodiment 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon), drawn unfolded as a flat stop. The printed distance
  from it to the lens is 5.411 mm.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. In that plane the lens forms
  an image of the mirror, so small wobbles of the mirror do no harm.
- Radius 3 across the scan line is printed as -44.853. That gives a focal length across of 16.20 and
  a magnification of -2.65. With -32.83 both printed values (18.803 and -3.691) are met, and the
  image lies in the same place as in the other embodiments. The corrected number is in the table.
- Printed: the incoming beam meets the mirror at 54 degrees to the lens axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
