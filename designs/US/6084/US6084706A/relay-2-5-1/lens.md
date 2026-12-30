# Mirror relay 2.5:1 of a laser pattern writer, used off the axis

- lens: US6084706A/relay-2-5-1
- source: US6084706A
- example: Code V listing "2.5:1 Reduction Relay" in text.md
- type: lithography, mirrors
- elements: 5
- surfaces: sphere, conic, mirror
- materials: refractive index
- configurations: 1
- object: finite
- magnification: -0.4
- numerical_aperture: 0.045
- wavelength_um: 0.3514
- reading: AI

## Description

A relay by Etec Systems that copies the row of laser spots in a machine that writes masks for
computer chips, 2.5 times smaller. The light passes a weak lens, a concave, a convex and a concave
mirror and a second lens. All parts have one common axis; the row of spots lies beside it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are at 351.4 nm, the reference color of the listing.
- Conic: z = c r² / (1 + sqrt(1 - (1+K) c² r²)), where c = 1/radius and r is the distance from the
  axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.445618 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.045.
- Field: object heights up to 82.1.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 433.1119 | 11.43 | 1.476662 | lens L1, fused silica |
| 2 | sphere | 2059.16 | 504.497417 | air |  |
| 3 | conic | -457.454 | -161.422512 | mirror | concave mirror M1 |
| 4 | sphere | -172.6529 | 164.125554 | mirror | convex mirror M2, stop |
| 5 | conic | -288.1122 | -169.840554 | mirror | concave mirror M3 |
| 6 | sphere | -86.80196 | -16.4540946 | 1.538878 | lens L2, BK7 |
| 7 | sphere | -72.56196 | -93.237736 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are refractive indices.

| surface | K |
|---|---|
| 3 | -1 |
| 5 | 0.079573 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -0.4 |  | 0.0004 | printed | title of the listing, "2.5:1" |
| bf | paraxial image from the last surface |  | -93.237736 | mm | 0.5 | printed | image distance (surface 25) in the listing |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The listing is in inches. All lengths here are multiplied by 25.4. Flat dummy surfaces are left
  out and their distances added.
- The machine works with 351.1, 351.4 and 363.8 nm; at 363.8 nm fused silica has the index 1.474723.
- Corrected misprint: the air space between lens L1 and mirror M1 is 6 inches (152.4 mm) longer here
  than the text says. With the printed spaces the light of a point spreads over 5 mm and the size is
  1:2.2. With 6 inches more it lands within 4 um and the size is 1:2.50000. Three spaces between
  flat dummy surfaces lie there (0.724474, 3.064582 and 2.000000 inch); which one lost its 6
  (6.724474, 9.064582 or 8.000000) the text does not show, and it makes no difference.
- The listing shifts the axis of the lenses by 2.718028 inch to the side of the row of spots. Here
  the object is shifted instead: it lies -69.0379 mm beside the axis and reaches from -44.45 to 38.1
  mm along the row, so its height is 69 to 82.1 mm. Rays on the axis say little.
- The table was read by an AI from the text of the patent and traced before it was taken.
