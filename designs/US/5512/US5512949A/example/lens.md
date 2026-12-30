# Laser scanning system for two beams, 3 lenses and a cylindrical mirror, 286.6 mm

- lens: US5512949A/example
- source: US5512949A
- example: The only example, CODE V listing in Tables 2A to 2D, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere, mirror, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 286.5928
- half_field_deg: 30
- wavelength_um: 0.67
- reading: AI

## Description

The part of a laser printer behind the polygon, by Xerox: two round lenses, a cylindrical lens and a
cylindrical mirror. Two beams run side by side. They leave the last mirror parallel to each other,
so their distance stays the same if the drum is a little out of place, and the scan lines stay
straight. Toric surfaces give it a different power across the scan line: there it images the mirror
facet onto the drum, so that a tilted facet does no harm. The table runs from the turning mirror to
the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 670 nm, the wavelength of the lasers.
- The mirrors are set square to the axis here. In the listing the cylindrical mirror is tilted by
  5.3848 degrees and the flat one by 53.7014 degrees about the axis of the cylinder curve, so that
  the light runs beside the lenses.

## System

- Object at infinity.
- Stop: 16.330176 in front of surface 1.
- Entrance pupil diameter 5.4.
- Half field: 30 degrees.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -185.94901 | 8 | 1.719653 |  |
| 2 | sphere | -573.98236 | 30 | air |  |
| 3 | sphere | -1632.15436 | 12 | 1.719653 |  |
| 4 | sphere | -122.45377 | 35.351581 | air |  |
| 5 | toroid | y: infinity, x: -49.77269 | 10 | 1.719653 |  |
| 6 | toroid | y: infinity, x: -85.49645 | 129.299274 | air |  |
| 7 | toroid | y: infinity, x: -177.10351 | -113.303233 | mirror | cylindrical mirror |
| 8 | sphere | infinity | 17 | mirror | flat folding mirror |
| 9 | sphere | infinity | 1.35 | 1.513906 | window |
| 10 | sphere | infinity | 18.410103 | air | window |
| 11 | sphere | infinity |  |  | image |

Materials are given by their refractive index at 670 nm: SF10 1.719653, BK7 1.513906.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 286.5928 | mm | 1.15 | printed | data of The only example, CODE V listing in Tables 2A to 2D, in text.md |
| bf | image distance behind the last surface along the scan line (BFL of the listing, plus the last distance) |  | 18.5463 | mm | 0.6 | printed | BFL 0.1362 and thickness 30 in the listing, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The listing names the glass of the three lenses SF10 in the surface table and SF16 in the index
  table. The index printed there, 1.719653, is that of SF10 at 670 nm. With it the printed focal
  length follows to the last digit.
- Check from 0 to 30 degrees: along the scan line the focus stays within 1.5 mm of the drum and the
  beam lands at 151.3 mm; half of the scan line is 151.4 mm.
- The part in front of the polygon (a cylindrical lens of BK7, 5 mm thick, radius 53.13117 mm across
  the scan line, and folding mirrors) is in text.md. It puts a line focus on the polygon.
- Across the scan line the image of the turning mirror lies 19.6 mm behind the lens, with a
  magnification of -0.624. The drum is at 18.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
