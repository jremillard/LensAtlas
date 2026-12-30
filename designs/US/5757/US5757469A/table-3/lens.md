# Double-pass Wynne-Dyson lens for flat panels, NA 0.18, the first pass, with elements for a small change of magnification

- lens: US5757469A/table-3
- source: US5757469A
- example: Table 3 (FIG. 8A), in text.md
- type: lithography, mirrors and lenses
- elements: 9
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.18
- object_field_mm: 50
- wavelength_um: 0.4358
- reading: AI

## Description

One half of a scanning projection system for large glass panels. A prism and two cemented lenses
stand in front of a big concave mirror. The light passes this group on the way to the mirror and
again on the way back. A second identical group turns the image upright.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent only names the glasses. The indexes at the g line (435.8 nm) are those of the catalogs
  of today: LAK7 (Hikari) for LaKN7, KF6 (Hikari) and SF2 (Schott). The text spells it LAKN7.

## System

- Object at a distance of 10.3763 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.18.
- Field: object heights up to 50.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 7 | 1.665386 | LAKN7 |
| 2 | sphere | 1999.9997 | 1 | air | LAKN7, plano-convex element |
| 3 | sphere | 1999.9997 | 6 | 1.665386 |  |
| 4 | sphere | infinity | 112.0661 | 1.665386 | LAKN7, plano-concave element |
| 5 | sphere | infinity | 23.5396 | 1.529831 | KF6 |
| 6 | sphere | -127.2866 | 143.5363 | 1.672503 | SF2 |
| 7 | sphere | -281.3477 | 727.0806 | air |  |
| 8 | sphere | -1008.2385 | -727.0806 | mirror | concave mirror |
| 9 | sphere | -281.3477 | -143.5363 | 1.672503 | SF2 |
| 10 | sphere | -127.2866 | -23.5396 | 1.529831 | KF6 |
| 11 | sphere | infinity | -100.1653 | 1.665386 | LAKN7 |
| 12 | sphere | infinity | -4 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are the index at 435.8 nm. The names of the glasses are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text: unit magnification |
| bf | distance to the intermediate image |  | 4 | mm | 0.016 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the first half of the projection system, from the reticle to the intermediate image. The
  second half is the same table in reverse order, so the image on the glass plate is upright and has
  the same size.
- The prisms that fold the light are drawn as straight blocks, as in the table.
- The stop is not marked. The concave mirror is taken: the text calls the system telecentric.
- Corrected misprint: the last distance is printed as 4.000, without its minus sign. The light runs
  to the left there, and the calculated image falls at -4.000.
- The table was read by an AI from the text of the patent and traced before it was taken.
