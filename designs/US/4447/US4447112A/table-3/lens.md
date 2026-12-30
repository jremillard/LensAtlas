# Two-element f-theta scan lens with a toric lens, table 3

- lens: US4447112A/table-3
- source: US4447112A
- example: Table 3-(a) to 3-(d), in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 60
- half_field_deg: 34.38
- wavelength_um: 0.8
- reading: AI

## Description

A lens by Canon for a laser printer. A turning mirror sweeps the laser beam, and only two lenses,
one round and one with a toric face, focus it on a straight line and make the spot move evenly. The
toric lens is bent much more across the line than along it. So small wobbles of the mirror do no
harm. The table is scaled to a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which color the refractive index holds. It is taken as the index for
  the laser light. 800 nm is the wavelength of an example in the text.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 60 (focal length divided by entrance pupil diameter).
- Half field: 34.38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6.55 | air | stop, turning mirror (polygon) |
| 2 | sphere | infinity | 1.28 | 1.77944 |  |
| 3 | sphere | 201.193 | 16.24 | air |  |
| 4 | cylinder | y: infinity, x: -46.717 | 5.65 | 1.59 |  |
| 5 | toroid | y: -45.786, x: -10.62 | 107.6674 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 100 | mm | 0.4 | printed | table 3-(b) |
| bf | image distance from the last surface | along the scan line | 107.67 | mm | 0.431 | printed | table 3-(b) |
| across_f | focal length across the scan line |  | 22.14 | mm | 0.089 | printed | table 3-(b) |
| across_im | image distance across the scan line | line focus on the turning mirror | 108.96 | mm | 0.436 | printed | table 3-(b) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon), drawn unfolded as a flat stop. The printed distance
  from it to the lens is 6.55 mm.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. In that plane the lens forms
  an image of the mirror, so small wobbles of the mirror do no harm.
- Printed effective F-number: 60 along the scan line and 100 across it. Printed focal length of the
  toric lens alone: 77.60 along and 22.02 across.
- The distance from the mirror to the lens is the printed object distance across the scan line. The
  field angle is not in the tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives 0.6 times the focal length as the largest image height. The lens is an
  f-theta lens (image height = focal length times angle), so the half field is 0.6 radians or 34.38
  degrees.
