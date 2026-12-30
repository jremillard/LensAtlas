# Double-pass Wynne-Dyson lens for flat panels, NA 0.2, the first pass, up to the intermediate image

- lens: US5757469A/table-1
- source: US5757469A
- example: Table 1 (FIG. 5A), in text.md
- type: lithography, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.2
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

- Object at a distance of 15.173 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.2.
- Field: object heights up to 50.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 120.1329 | 1.665386 | LAKN7 |
| 2 | sphere | infinity | 26.1855 | 1.529831 | KF6 |
| 3 | sphere | -125.9625 | 143.5505 | 1.672503 | SF2 |
| 4 | sphere | -280.7935 | 727.8927 | air |  |
| 5 | sphere | -1010.6241 | -727.8927 | mirror | concave mirror |
| 6 | sphere | -280.7935 | -143.5505 | 1.672503 | SF2 |
| 7 | sphere | -125.9625 | -26.1855 | 1.529831 | KF6 |
| 8 | sphere | infinity | -101.7174 | 1.665386 | LAKN7 |
| 9 | sphere | infinity |  |  | image |

Materials are the index at 435.8 nm. The names of the glasses are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text: unit magnification |
| bf | distance to the intermediate image |  | 101.7174 | mm | 0.407 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the first half of the projection system, from the reticle to the intermediate image inside
  the folding prism. The second half is the same table in reverse order, so the image on the glass
  plate is upright and has the same size.
- The prisms that fold the light are drawn as straight blocks, as in the table.
- The stop is not marked. The concave mirror is taken: the text calls the system telecentric.
- The table was read by an AI from the text of the patent and traced before it was taken.
