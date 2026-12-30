# Two-element f-theta scan lens with toric faces, embodiment 5

- lens: US5031979A/embodiment-5
- source: US5031979A
- example: Embodiment 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 30.0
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
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.411 | air | stop, turning mirror (polygon) |
| 2 | cylinder | y: infinity, x: -6.012 | 1.509 | 1.71221 |  |
| 3 | sphere | -954.926 | 7.245 | air |  |
| 4 | sphere | -36.528 | 4.638 | 1.67500 |  |
| 5 | toroid | y: -25.488, x: -7.386 | 104.3453 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 100 | mm | 0.4 | printed | line above the table of embodiment 5 |
| across_f | focal length across the scan line |  | 15.636 | mm | 0.063 | printed | line above the table of embodiment 5 |
| across_m | magnification across the scan line | line focus on the turning mirror | -4.352 |  | 0.0174 | printed | line above the table of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon), drawn unfolded as a flat stop. The printed distance
  from it to the lens is 5.411 mm.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. In that plane the lens forms
  an image of the mirror, so small wobbles of the mirror do no harm.
- Radius 4 along the scan line is printed as -24.488. That gives a focal length of 89.9 instead of
  the printed 100. With -25.488, the number of embodiment 1, which has the same radii along the
  line, it is 100.0. The corrected number is in the table.
- Printed: the incoming beam meets the mirror at 54 degrees to the lens axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
