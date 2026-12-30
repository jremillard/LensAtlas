# Single f-theta lens with a cylinder lens near the drum, f/100, embodiment 6

- lens: US4571035A/embodiment-6
- source: US4571035A
- example: Embodiment 6, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 100
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A very simple scan lens for a laser printer. A turning mirror sweeps the beam. One round lens
focuses it on a line and makes the spot move evenly. A cylinder lens near the drum bends the light
only across the line, so that small errors of the mirror do no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which color the refractive index holds.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 100 (focal length divided by entrance pupil diameter).
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 118.2 | air | stop, turning mirror (polygon) |
| 2 | sphere | -4500 | 10 | 1.80000 |  |
| 3 | sphere | -228.073 | 245.69 | air |  |
| 4 | cylinder | y: infinity, x: 25.36 | 7 | 1.52000 |  |
| 5 | sphere | infinity | 50.00084 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line | 300 | mm | 0.3 | printed | text above embodiment 1, f1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror, drawn unfolded as a flat stop, at the printed place of the
  entrance pupil.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. The lens makes an image of
  this line at the drum.
- The table doesn't say in which plane the third surface is curved. The text says that the cylinder
  lens bends the light across the scan line, and only this fits: both planes then have their image
  50.0 mm behind the last surface.
- The focal length of 300 mm belongs to the round lens; the cylinder lens doesn't change it along
  the scan line.
- The table was read by an AI from the text of the patent and traced before it was taken.
