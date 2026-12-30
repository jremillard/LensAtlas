# Block of plastic with lenses made of air, 0.73 mm, f/1

- lens: US3976364A/fig-4a
- source: US3976364A
- example: FIG. 4A, first table, in text.md
- type: other lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens turned inside out: three air pockets in a solid block of acrylic act as lenses. Most of the
surfaces bend the light without any spherical aberration (aplanatic surfaces) or not at all. The
object sits in the block.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. The patent gives no unit; mm is used here.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The table is turned round: light comes in parallel at the top of the block and is focused on the
  object. The patent did its own test of the lens in the same way.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 0.73.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.094874 | 0.125 | 1.491/61.6 | surface 57 |
| 2 | -10.990797 | 0.06 | air | surface 56 |
| 3 | 1.390682 | 0.5 | 1.491/61.6 | surface 52 |
| 4 | 1.82348 | 0.06 | air | surface 50 |
| 5 | 0.707941 | 0.5 | 1.491/61.6 | surface 48 |
| 6 | 0.68275 | 0.06 | air | surface 42 |
| 7 | 0.25 | 0.417673 | 1.491/61.6 | surface 40 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus inside the last piece of plastic |  | 0.417673 | mm | 0.0004 | printed | table, text.md: separation from object 36 |
| lsa_0.1 | longitudinal spherical aberration of the ray at height 0.1, toward the lens | real ray | 0.0002 | mm | 3e-05 | printed | table of the ray heights, text.md |
| lsa_0.2 | longitudinal spherical aberration of the ray at height 0.2, toward the lens | real ray | 0.00075 | mm | 3e-05 | printed | table of the ray heights, text.md |
| lsa_0.3 | longitudinal spherical aberration of the ray at height 0.3, toward the lens | real ray | 0.00165 | mm | 3e-05 | printed | table of the ray heights, text.md |
| lsa_0.4 | longitudinal spherical aberration of the ray at height 0.4, toward the lens | real ray | 0.00287 | mm | 3e-05 | printed | table of the ray heights, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The four printed values of the spherical aberration follow to the last digit.
- The patent prints the lens for about f/1. An entrance pupil as wide as the focal length is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
