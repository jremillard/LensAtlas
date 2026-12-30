# Single f-theta lens with a long barrel-shaped toroid near the drum, example 12

- lens: US5005928A/example-12
- source: US5005928A
- example: Example 12, tables 9 and 15, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

A scan optics by Ricoh for a laser printer with only one round lens. The beam already comes together
a little when it meets the turning mirror. A long thin plastic lens near the drum bends the light
across the scan line. One of its faces is shaped like the inside of a barrel, which keeps the spot
small up to the ends of the line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is taken as the one for the laser light. The patent does not say so; 1.51118 of
  another table is the glass BK7 at 780 nm.
- Radii with two values: y: is in the plane of the scan line (y-z), x: in the plane across it (x-z).
  Each toroid is the curve of the plane of the scan line turned about an axis parallel to this line.

## System

- Object at a distance of -520.1 from surface 1.
- Stop: 28 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -160 | 15 | 1.57221 |  |
| 2 | sphere | -60.219 | 95 | air |  |
| 3 | toroid | y: -1400, x: -12 | 3 | 1.48519 | barrel-shaped toroid |
| 4 | toroid | y: -1400, x: -6.42 | 30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | along the scan line | 30 | mm | 0.6 | printed | table 15, d4 |
| across_im | image distance across the scan line | line focus on the turning mirror | 30 | mm | 3.5 | printed | table 15, d4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the beam that meets the lens is not parallel. Without the lens it would come
  together 548.1 mm behind the turning mirror (printed), so 520.1 mm behind surface 1. This is a
  virtual object, and its distance is negative.
- The stop is the turning mirror, 28 mm in front of the lens. As the mirror turns, the point where
  the beam would come together moves on a circle around it.
- Across the scan line the light doesn't come from infinity: a cylinder lens before the mirror,
  which is not in the table, focuses the beam to a line on the mirror. The lens makes an image of
  this line at the drum.
- Printed: focal length of the round lens 160 mm. The table gives 160.00 mm. Distance from the
  mirror to the drum 171 mm; the table adds up to 171 mm.
- Printed: the scan covers 90 degrees and about 226 mm.
- Across the scan line the image of the mirror lies 30.8 mm behind the lens on the axis, the drum at
  30 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
