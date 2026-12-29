# Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6

- lens: US5241423A/table-3
- source: US5241423A
- example: Table 3, FIG. 10, in text.md
- type: lithography, mirrors and lenses
- elements: 15
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- object_field_mm: 120
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with a krypton fluoride laser (248 nm), by IBM,
from the patent "High resolution reduction catadioptric relay lens". Lenses in front of a beam
splitter cube send almost parallel light to a concave mirror. The mirror does most of the focusing,
and more lenses behind the cube form the picture on the wafer. A lens stands in front of the mirror
and is passed twice. All glass is fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index of fused silica at 248 nm, as printed.

## System

- Object at a distance of 115 from surface 1.
- Stop: surface 22.
- Numerical aperture at the object 0.15.
- Field: object heights up to 60.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 370.2948 | 30 | 1.5085507 | patent surface 301 |
| 2 | sphere | -196.6212 | 2 | air | patent surface 302 |
| 3 | sphere | -195.9992 | 21 | 1.5085507 | patent surface 303 |
| 4 | sphere | 281.8649 | 104 | air | patent surface 304 |
| 5 | sphere | -111.9241 | 21 | 1.5085507 | patent surface 305 |
| 6 | sphere | -100.9789 | 7.5 | air | patent surface 306 |
| 7 | sphere | -97.6046 | 21 | 1.5085507 | patent surface 307 |
| 8 | sphere | -189.1799 | 2 | air | patent surface 308 |
| 9 | sphere | -649.7924 | 34 | 1.5085507 | patent surface 309 |
| 10 | sphere | -159.9606 | 104 | air | patent surface 310 |
| 11 | sphere | 3078.1555 | 28 | 1.5085507 | patent surface 311 |
| 12 | sphere | -455.0276 | 12 | air | patent surface 312 |
| 13 | sphere | -238.3554 | 19 | 1.5085507 | patent surface 313 |
| 14 | sphere | -407.0824 | 2 | air | patent surface 314 |
| 15 | sphere | 204.3396 | 18 | 1.5085507 | patent surface 315 |
| 16 | sphere | 170.3065 | 53 | air | patent surface 316 |
| 17 | sphere | infinity | 85 | 1.5085507 | beam splitter cube, outside, patent surface 317 |
| 18 | sphere | infinity | 85 | 1.5085507 | beam splitter cube, diagonal, patent surface 318 |
| 19 | sphere | infinity | 0 | air | beam splitter cube, outside, patent surface 319 |
| 20 | sphere | infinity | 20 | 1.5085507 | patent surface 320 |
| 21 | sphere | -825.0556 | 7.5 | air | patent surface 321 |
| 22 | sphere | -383.2405 | -7.5 | mirror | concave mirror, stop, patent surface 322 |
| 23 | sphere | -825.0556 | -20 | 1.5085507 | patent surface 321 |
| 24 | sphere | infinity | 0 | air | patent surface 320 |
| 25 | sphere | infinity | -85 | 1.5085507 | beam splitter cube, outside, patent surface 319 |
| 26 | sphere | infinity | -85 | 1.5085507 | beam splitter cube, diagonal, patent surface 318 |
| 27 | sphere | infinity | -1 | air | beam splitter cube, outside, patent surface 323 |
| 28 | sphere | -56.5102 | -12 | 1.5085507 | patent surface 324 |
| 29 | sphere | -387.1705 | -0.25 | air | patent surface 325 |
| 30 | sphere | -229.1068 | -5 | 1.5085507 | patent surface 326 |
| 31 | sphere | -44.8281 | -6.2 | air | patent surface 327 |
| 32 | sphere | -46.1373 | -7.5 | 1.5085507 | patent surface 328 |
| 33 | sphere | -52.1721 | -2 | air | patent surface 329 |
| 34 | sphere | -64.1946 | -19.6 | 1.5085507 | patent surface 330 |
| 35 | sphere | -526.9378 | -0.5991 | air | patent surface 331 |
| 36 | sphere | infinity |  |  | image |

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

- Surface 326: the patent prints the radius -229.1068. With the other sign the magnification is
  0.2504 and the image lies near the printed place; as printed, the light on the axis does not meet
  at all (over 400 waves). So the sign is corrected here.
- Signs: the patent gives the radii after the mirror as the light meets them there. Here they have
  the sign for one fixed direction, and so do the lens surfaces next to the mirror that are passed
  twice.
- Field: the patent gives a circular field of 30 mm diameter on the wafer. With the reduction of 4
  times that is 120 mm on the mask.
- The stop is at the mirror, as the text says.
- The beam splitter cube sends the light to the side. Its diagonal is drawn straight here, as in the
  table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
