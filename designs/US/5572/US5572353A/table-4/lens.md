# Laser scanner with a cylindrical mirror and a toric lens

- lens: US5572353A/table-4
- source: US5572353A
- example: Table 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, mirror, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

The optics between the turning mirror and the drum of a laser printer, by Asahi Optical (Pentax). A
curved mirror takes the place of the usual lens and makes the beam move evenly over the drum. A thin
toric lens near the drum gathers the light across the scan line, so that a tilted mirror facet does
no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.
- The beam runs together already before it meets the curved mirror: along the scan line it would
  come to a point 215 mm behind the mirror without it (S in the patent). Across the scan line the
  light spreads from the turning mirror, 93 mm in front (P).
- The patent counts radii and distances along the path of the light. Here they are negative after
  the mirror.

## System

- Object at a distance of -215 from surface 1.
- Stop: 93 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -293.716, x: infinity | -33.912 | mirror |  |
| 2 | toroid | y: 2250, x: -18.5 | -5 | 1.48617 |  |
| 3 | sphere | 2250 | -50 | air |  |
| 4 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | -50 | mm | 0.2 | printed | the distance to the drum in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is shown without the small tilts: in the patent it falls on the turning mirror at 4
  degrees and on the curved mirror at 2.4 degrees, and the toric lens is moved by 1.5 mm, so that
  the scan line stays straight.
- The image height is K times the scan angle, with K = 125 mm (scanning coefficient). K = (S + P) Q
  / S with 1/Q = 1/S + 2/R gives the printed value.
- The rear face of the toric lens has only one radius in the table. With the same radius in both
  directions the light comes together on the drum along and across the line, as it should.
- Left out: tables 5 and 7 are this lens with one or two thin glass prisms behind it, table 9 is
  nearly the lens of table 6 with a prism. In table 10, with a spherical mirror, the light comes
  together about 5 mm behind the drum across the scan line, so a number there may be misprinted.
- The table was read by an AI from the text of the patent and traced before it was taken.
