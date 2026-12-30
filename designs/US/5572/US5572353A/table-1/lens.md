# Laser scanner with a cylindrical mirror and a toric lens

- lens: US5572353A/table-1
- source: US5572353A
- example: Table 1, in text.md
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
  come to a point 181 mm behind the mirror without it (S in the patent). Across the scan line the
  light spreads from the turning mirror, 76 mm in front (P).
- The patent counts radii and distances along the path of the light. Here they are negative after
  the mirror.

## System

- Object at a distance of -181 from surface 1.
- Stop: 76 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -250.066, x: infinity | -50 | mirror |  |
| 2 | toroid | y: 3000, x: -9.8 | -3 | 1.48617 |  |
| 3 | sphere | 3000 | -21.93 | air |  |
| 4 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | -21.93 | mm | 0.2 | printed | the distance to the drum in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is shown without the small tilts: in the patent it falls on the turning mirror at 4
  degrees and on the curved mirror at about 2.5 degrees, and the toric lens is moved by up to 2 mm,
  so that the scan line stays straight.
- The image height is K times the scan angle, with K = 105 mm (scanning coefficient). K = (S + P) Q
  / S with 1/Q = 1/S + 2/R gives the printed value.
- The rear face of the toric lens has only one radius in the table. With the same radius in both
  directions the light comes together on the drum along and across the line, as it should.
- The radius of surface 2 across the scan line is printed as -9.800. The other tables have positive
  numbers there, and only +9.8 brings the light together on the drum, so the sign is taken as a
  misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
