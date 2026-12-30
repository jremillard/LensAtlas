# Wynne-Dyson 1x stepper lens, NA 0.30, field radius 16.8 mm

- lens: US4391494A/table-1
- source: US4391494A
- example: Table I (FIG. 11 to 15), in text.md
- type: lithography, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.3
- object_field_mm: 16.8
- wavelength_um: 0.4358
- reading: AI

## Description

The projection lens of an early Ultratech stepper. One prism, a plano-convex lens and a meniscus
lens are cemented together in front of a concave mirror. Light goes through the glass block, returns
from the mirror and goes through the block again. It copies the reticle onto the wafer at the same
size with violet light, 405 and 436 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent only names the glasses. The indexes at the g line (435.8 nm) are those of the catalogs
  of today: LAK7 (Hikari) for LaKN7, KF6 (Hikari) and SF2 (Schott).

## System

- Object at a distance of 1.79 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.30.
- Field: object heights up to 16.8.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.8 | 1.665386 | prism (LAKN7), its face towards the reticle |
| 2 | sphere | infinity | 10.02 | 1.529831 | plano-convex lens (KF6), cemented |
| 3 | sphere | -35 | 37.6 | 1.672503 | meniscus lens (SF2), cemented |
| 4 | sphere | -74.95 | 189.37 | air |  |
| 5 | sphere | -264 | -189.37 | mirror | concave mirror |
| 6 | sphere | -74.95 | -37.6 | 1.672503 | way back through the meniscus lens |
| 7 | sphere | -35 | -10.02 | 1.529831 |  |
| 8 | sphere | infinity | -26.8 | 1.665386 |  |
| 9 | sphere | infinity | -1.79 | air | face of the prism towards the wafer |
| 10 | sphere | infinity |  |  | image |

Materials are the index at 435.8 nm. The names of the glasses are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text: image identical in size |
| bf | distance from the prism to the wafer |  | 1.79 | mm | 0.00716 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the surfaces once, from the reticle to the mirror. The way back is added here.
- The prism bends the light by total reflection. It is drawn here as a straight block of the
  thickness in the table.
- The table has the radii without signs. All spherical surfaces are concave towards the prism, as
  the text describes.
- The stop is not marked. The concave mirror is taken, because that makes the system symmetric and
  telecentric.
- With the catalog glasses the image falls 5 µm from the plane of the table. There the light of one
  point at the edge of the field stays within 0.4 µm.
- The table was read by an AI from the text of the patent and traced before it was taken.
