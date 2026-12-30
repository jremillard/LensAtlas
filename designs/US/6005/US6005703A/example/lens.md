# Laser scanning lens of two thick plastic toroids

- lens: US6005703A/example
- source: US6005703A
- example: EXAMPLE, laser print head optical components, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 28
- wavelength_um: 0.78
- reading: AI

## Description

The scanning lens of a laser printer, by Lexmark: two thick lenses of polystyrene. The first surface
and the last one have a coating against reflections, because light that goes back to the mirror
wheel would make a ghost line. Toroidal surfaces image the mirror facet onto the drum across the
scan line. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.
- Toroid: y is along the scan line, x across it. The arc across the scan line is turned about a line
  parallel to x with the radius y. The patent does not tell which way; this one gives the slightly
  better focus.

## System

- Object at a distance of -1166.4 from surface 1.
- Stop: 38.6 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 28 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -1064.4, x: -115.6 | 20.576 | 1.578627 | element 1, polystyrene |
| 2 | toroid | y: -123.5, x: -28.72 | 77.98 | air | flat folding mirror 59.98 behind it, left out |
| 3 | toroid | y: 344.1, x: -37.838 | 29.458 | 1.578627 | element 2, polystyrene |
| 4 | toroid | y: 1004.7, x: -24.099 | 85.02 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image along the scan line (y) | from the last surface | 85.02 | mm | 2 | printed | EXAMPLE, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The beam runs together weakly along the scan line. The lens in front of the mirror (index
  1.573456, 42.5 mm cylinder, then a sphere of 731 mm, 3.55 mm thick) has a focal length of 1275 mm
  there and stands 69.7 mm in front of the mirror, so the beam would meet 1205 mm behind the mirror.
  This is calculated.
- Across the scan line the same lens makes a line focus about 0.6 mm in front of the mirror.
- Check with real rays: the beam lands at 0.0, 44.0, 66.0, 88.2 mm for 0, 14, 21 and 28 degrees. The
  focus stays within 1.7 mm of the drum along the scan line and 4.7 mm across it, with the line
  focus on the mirror.
- The half field of 28 degrees is a choice; the patent prints no scan angle. It gives a line of 176
  mm.
- The patent gives the radii with the words convex and concave instead of signs. The signs here
  follow them.
- The table was read by an AI from the text of the patent and traced before it was taken.
