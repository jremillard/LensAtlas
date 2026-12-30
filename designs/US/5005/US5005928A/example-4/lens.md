# Wide f-theta scan lens with a long barrel-shaped toroid near the drum, example 4

- lens: US5005928A/example-4
- source: US5005928A
- example: Example 4, tables 1 and 5, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 52.8
- wavelength_um: 0.78
- reading: AI

## Description

A scan lens by Ricoh for a laser printer. Two round lenses make the scanned spot move evenly. A long
thin plastic lens stands nearer to the drum. It bends the light only across the scan line. One of
its faces is shaped like the inside of a barrel, which keeps the spot small up to the ends of the
line, over a very wide angle of 106 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is taken as the one for the laser light. The patent does not say so; 1.51118 is
  the glass BK7 at 780 nm.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).
  Each toroid is the curve of the plane of the scan line turned about an axis parallel to this line.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 52.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26 | air | stop, turning mirror (polygon) |
| 2 | sphere | -186 | 12.7 | 1.51118 |  |
| 3 | sphere | -103 | 3.4 | air |  |
| 4 | sphere | -440 | 18.6 | 1.76605 |  |
| 5 | sphere | -99.484 | 58.8 | air |  |
| 6 | toroid | y: -850, x: -20 | 3 | 1.48519 | barrel-shaped toroid |
| 7 | toroid | y: -850, x: -10.5 | 60 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from the last surface | along the scan line | 60 | mm | 0.7 | printed | table 5, d6 |
| across_im | image distance across the scan line | line focus on the turning mirror | 60 | mm | 1.5 | printed | table 5, d6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror, drawn unfolded as a flat stop, 26 mm in front of the lens.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. The lens makes an image of
  this line at the drum.
- Printed: focal length of the two round lenses alone 120.0 mm. They give 119.9997 mm.
- Printed: distance from the mirror to the drum 182.5 mm. The table adds up to 182.5 mm.
- Printed: the scan covers 105.6 degrees and 219.4 mm.
- Across the scan line the image of the mirror lies 59.9 mm behind the lens on the axis, the drum at
  60 mm. The patent shows a similar small curve of the field in its figures.
- The table was read by an AI from the text of the patent and traced before it was taken.
