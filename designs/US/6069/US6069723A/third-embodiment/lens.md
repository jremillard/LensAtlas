# Laser scanning optics with an f-theta mirror and one lens, scan width 297 mm

- lens: US6069723A/third-embodiment
- source: US6069723A
- example: Third embodiment, first arrangement, FIG. 6, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid or cylinder, mirror, tilted and decentered
- materials: mirror, model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- wavelength_um: 0.78
- reading: AI

## Description

A scanner for a laser printer, by Ricoh. A curved mirror does most of what a scanning lens does:
it focuses three laser beams along the scan line and makes them run at a steady speed. A long bent
lens, a barrel in shape, images the facet of the turning mirror onto the drum. The mirror is moved
sideways so that the light leaves beside the turning mirror, and the lens is moved and turned so
that the scan line stays straight. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the curve in the plane y, z has the radius y, K and the terms A_n y^n. It is turned
  about the line parallel to y through the center of curvature of the radius x. So the radius
  across the scan line is 69.2 - z(y).
- y is the direction of the scan line, x the direction across it.

## System

- Object at a distance of 1724 from surface 1. It is the point from which the light of the
  coupling lens seems to come.
- Stop: 124.179 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | even asphere | -405.046 | -105.53 | mirror | f-theta mirror |
| 3 | coordinate break |  | 0 |  |  |
| 4 | toroid | y: 692.522, x: 69.2 | -3.254 | 1.5721 | long lens, barrel toroid |
| 5 | toroid | y: 667.087, x: 30.8 | 0 | air |  |
| 6 | coordinate break |  | -122.27 |  |  |
| 7 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.46661 | 3.12269E-10 | -9.19756E-15 | -1.14431E-18 | -1.39095E-23 |
| 4 | -1.7171 | -8.45792E-10 | 1.09879E-14 | 1.47422E-18 | 2.92312E-23 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 14 | 0 | 0 | 0 | 0 | decenter first |
| 3 | -6.4 | 0 | 0 | -1.28 | 0 | decenter first |
| 6 | -7.6 | 0 | 0 | 1.28 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 40 deg | 148.5 | mm | 1.5 | printed | half of the scan width of 297 mm in the text; the angle is calculated |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: the beam lands at 0, 55.8, 111.6 and 148.8 mm for 0, 15, 30 and 40
  degrees. The focus along the scan line stays within 0.7 mm of the drum and across it (with the
  light starting as a line on the turning mirror) within 1.7 mm. The scan line is straight within
  0.12 mm.
- The light is slightly divergent: the laser stands 12.569 mm in front of the coupling lens (radii
  infinity and -10.2987, thickness 3, index 1.712205), a little inside its focus. From these
  numbers its light seems to come from a point 1600 mm in front of the turning mirror. That
  distance is calculated, not printed.
- The directions of the shifts and of the tilt of 1.280 degrees were found by tracing: only this
  choice gives a straight scan line and a sharp focus at the ends. The tilts of 0.2 degrees
  (mirror) and 0.05 degrees (lens) in the plane of the scan are left out: they balance the turning
  mirror, whose facet moves while it turns.
- The coupling lens and the cylinder lens in front of the turning mirror are printed too (cylinder
  radius 29.5, thickness 3, index 1.511176, 57.8 mm in front of the mirror). The patent also has a
  second arrangement with two lasers and the same mirror and long lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
