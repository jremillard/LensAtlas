# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6

- lens: US5241423A/table-5
- source: US5241423A
- example: Table 5, FIG. 12, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- object_field_mm: 52
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with a krypton fluoride laser (248 nm), by IBM,
from the patent "High resolution reduction catadioptric relay lens". Lenses in front of a beam
splitter cube send almost parallel light to a concave mirror. The mirror does most of the focusing,
and more lenses behind the cube form the picture on the wafer. The mirror is the back of a thick
lens (a Mangin mirror). All glass is fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index of fused silica at 248 nm, as printed.

## System

- Object at a distance of 3.2 from surface 1.
- Stop: surface 19.
- Numerical aperture at the object 0.15.
- Field: object heights up to 26.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 123.3741 | 15.0029 | 1.5085507 | patent surface 501 |
| 2 | sphere | 407.9745 | 0.5025 | air | patent surface 502 |
| 3 | sphere | 247.922 | 25.9982 | 1.5085507 | patent surface 503 |
| 4 | sphere | -301.6128 | 10.0065 | air | patent surface 504 |
| 5 | sphere | -77.1852 | 20.9961 | 1.5085507 | patent surface 505 |
| 6 | sphere | -72.9392 | 6.8449 | air | patent surface 506 |
| 7 | sphere | 114.6524 | 9.5051 | 1.5085507 | patent surface 507 |
| 8 | sphere | 89.3922 | 11.347 | air | patent surface 508 |
| 9 | sphere | -60.3066 | 9.506 | 1.5085507 | patent surface 509 |
| 10 | sphere | -86.8179 | 41.2581 | air | patent surface 510 |
| 11 | sphere | 234.3202 | 15.0019 | 1.5085507 | patent surface 511 |
| 12 | sphere | 194.5769 | 3.0012 | air | patent surface 512 |
| 13 | sphere | 79.4623 | 15.0042 | 1.5085507 | patent surface 513 |
| 14 | sphere | 61.2837 | 15.0058 | air | patent surface 514 |
| 15 | sphere | infinity | 35 | 1.5085507 | beam splitter cube, outside, patent surface 515 |
| 16 | sphere | infinity | 35 | 1.5085507 | beam splitter cube, diagonal, patent surface 516 |
| 17 | sphere | infinity | 5.0056 | air | beam splitter cube, outside, patent surface 517 |
| 18 | sphere | -179.4187 | 10.0012 | 1.5085507 | patent surface 518 |
| 19 | sphere | -158.6218 | -10.0012 | mirror | back side of the glass, coated as a mirror, stop, patent surface 519 |
| 20 | sphere | -179.4187 | -5.0056 | air | patent surface 518 |
| 21 | sphere | infinity | -35 | 1.5085507 | beam splitter cube, outside, patent surface 517 |
| 22 | sphere | infinity | -35 | 1.5085507 | beam splitter cube, diagonal, patent surface 516 |
| 23 | sphere | infinity | -0.9026 | air | beam splitter cube, outside, patent surface 520 |
| 24 | sphere | -52.4412 | -9.5028 | 1.5085507 | patent surface 521 |
| 25 | sphere | -921.1127 | -0.4015 | air | patent surface 522 |
| 26 | sphere | -85.1741 | -8.3991 | 1.5085507 | patent surface 523 |
| 27 | sphere | -357.8853 | -2.0022 | air | patent surface 524 |
| 28 | sphere | -87.1228 | -2.9024 | 1.5085507 | patent surface 525 |
| 29 | sphere | 3505 | -0.5 | air | patent surface 526 |
| 30 | sphere | 483.0228 | -24.2156 | 1.5085507 | patent surface 527 |
| 31 | sphere | -429.6715 | -0.1903 | air | patent surface 528 |
| 32 | sphere | infinity |  |  | image |

The number in the material column is the index at the wavelength of the laser. A mirror sends the
light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 514: this patent prints the radius 62.2837, the earlier patent US5089913A with the same
  text prints 61.2837. With 61.2837 the magnification is 0.2500, the image lies at the printed place
  and the light on the axis meets within 0.1 waves, so that value is used here.
- Surfaces 515 and 516: both patents print the thickness 0 on the way to the mirror and 35 on the
  way back. It is the same cube, so 35 is used for both, and the image fits.
- Signs: the patent gives the radii after the mirror as the light meets them there. Here they have
  the sign for one fixed direction, and so do the lens surfaces next to the mirror that are passed
  twice.
- Field: the patent gives a circular field of 13 mm diameter on the wafer. With the reduction of 4
  times that is 52 mm on the mask.
- The stop is at the mirror, as the text says.
- The beam splitter cube sends the light to the side. Its diagonal is drawn straight here, as in the
  table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
