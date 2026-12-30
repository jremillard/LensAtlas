# Laser scanning lens of gradient-index plastic, 2 elements, 242 mm

- lens: US5940200A/embodiment-2
- source: US5940200A
- example: Second embodiment, Table 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, gradient index, toroid or cylinder
- materials: gradient index
- configurations: 1
- object: infinity
- half_field_deg: 24
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Pentax. The index of the main lens falls from the middle to
the edge, so one simple lens does the work of two. The second lens near the drum flattens the focus
across the scan line. Toric surfaces give it a different power across the scan line: there it images
the mirror facet onto the drum, so that a tilted facet does no harm. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- The patent does not name the wavelength of the index. 780 nm is usual for such lasers and only a
  guess.
- Gradient index: n(r) = N0 + N1 r², where r is the distance from the axis.
- Scanning coefficient: distance on the drum per radian of the scan angle.

## System

- Object at infinity.
- Stop: 75.51 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 24 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 700 | 10 | gradient 1 |  |
| 2 | sphere | -170 | 140 | air |  |
| 3 | toroid | y: -900, x: 38.5 | 5 | 1.48617 |  |
| 4 | sphere | -800 | 96.91 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.78 | 1.55 | -6.0e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 24 deg | 101.37 | mm | 0.6 | printed | scanning coefficient of Table 3 times the angle, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints no scan angle. 24 degrees is chosen here for the check.
- Ray trace through the gradient: focal length 241.36 mm along the scan line, paraxial image 97.56
  mm behind the lens. Up to 24 degrees the focus along the scan line stays within 0.7 mm of the
  drum. At 24 degrees the beam lands 101.4 mm from the middle; scanning coefficient times angle is
  101.4 mm.
- Across the scan line the focus of a beam whose line focus stands 15 mm in front of the mirror (as
  the printed cylindrical lens puts it) lies between -9 and +1 mm from the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
