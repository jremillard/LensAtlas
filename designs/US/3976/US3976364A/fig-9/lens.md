# Air lenses in water, held by glass shells, 0.69 mm

- lens: US3976364A/fig-9
- source: US3976364A
- example: Second table, FIG. 4B, in text.md
- type: other lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Two pockets of air with curved glass walls, standing in water. The air between the glass shells does
the focusing. Most of the surfaces bend the light without spherical aberration or not at all.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. The patent gives no unit; mm is used here.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The table is turned round: light comes in parallel at the top and is focused on the object in the
  water.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.33 | surface 172 |
| 2 | 0.45583 | 0.125 | 1.517/64.2 | surface 170 |
| 3 | -100 | 0.25 | air | surface 168 |
| 4 | 0.82513 | 0.125 | 1.517/64.2 | surface 166 |
| 5 | 1.24404 | 0.49663 | 1.33 | surface 164 |
| 6 | 0.34916 | 0.125 | 1.517/64.2 | surface 162 |
| 7 | 0.53027 | 0.06 | air | surface 160 |
| 8 | 0.18684 | 0.06 | 1.517/64.2 | surface 158 |
| 9 | 0.25 | 0.25 | 1.33 | surface 156 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus in the water behind the last surface |  | 0.25 | mm | 0.001 | printed | table, text.md: d of surface 156 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Media: water 1.33, glass shells 1.517, air in the pockets. The text describes them; the focus
  follows only with this order.
- The table was read by an AI from the text of the patent and traced before it was taken.
