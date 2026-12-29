# Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6

- lens: US5241423A/table-4
- source: US5241423A
- example: Table 4, FIG. 11, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- object_field_mm: 52
- wavelength_um: 0.193
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with an ultraviolet laser, by IBM, from the patent
"High resolution reduction catadioptric relay lens". Lenses in front of a beam splitter cube send
almost parallel light to a concave mirror. The mirror does most of the focusing, and more lenses
behind the cube form the picture on the wafer. The mirror is the back of a thick lens (a Mangin
mirror). All glass is fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index as printed for this table, 1.5607691. That fits fused silica
  at 193 nm (argon fluoride laser), not at 248 nm.

## System

- Object at a distance of 3.2 from surface 1.
- Stop: surface 19.
- Numerical aperture at the object 0.15.
- Field: object heights up to 26.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 90.5124 | 15.0029 | 1.5607691 | patent surface 401 |
| 2 | sphere | 142.8582 | 1.5025 | air | patent surface 402 |
| 3 | sphere | 182.2398 | 25.9982 | 1.5607691 | patent surface 403 |
| 4 | sphere | -299.07 | 9.74 | air | patent surface 404 |
| 5 | sphere | -86.3963 | 20.8177 | 1.5607691 | patent surface 405 |
| 6 | sphere | -85.4725 | 21.4984 | air | patent surface 406 |
| 7 | sphere | -241.1435 | 9.5051 | 1.5607691 | patent surface 407 |
| 8 | sphere | -279.9286 | 11.347 | air | patent surface 408 |
| 9 | sphere | -65.7503 | 9.515 | 1.5607691 | patent surface 409 |
| 10 | sphere | -122.0252 | 14.9563 | air | patent surface 410 |
| 11 | sphere | -467.2583 | 15.0053 | 1.5607691 | patent surface 411 |
| 12 | sphere | -421.69 | 3.0012 | air | patent surface 412 |
| 13 | sphere | 92.35 | 15.0042 | 1.5607691 | patent surface 413 |
| 14 | sphere | 64.0283 | 15.0038 | air | patent surface 414 |
| 15 | sphere | infinity | 35 | 1.5607691 | beam splitter cube, outside, patent surface 415 |
| 16 | sphere | infinity | 35 | 1.5607691 | beam splitter cube, diagonal, patent surface 416 |
| 17 | sphere | infinity | 5.0056 | air | beam splitter cube, outside, patent surface 417 |
| 18 | sphere | -199.4415 | 10.0012 | 1.5607691 | patent surface 418 |
| 19 | sphere | -161.8844 | -10.0012 | mirror | back side of the glass, coated as a mirror, stop, patent surface 419 |
| 20 | sphere | -199.4415 | -5.0056 | air | patent surface 418 |
| 21 | sphere | infinity | -35 | 1.5607691 | beam splitter cube, outside, patent surface 417 |
| 22 | sphere | infinity | -35 | 1.5607691 | beam splitter cube, diagonal, patent surface 416 |
| 23 | sphere | infinity | -0.9026 | air | beam splitter cube, outside, patent surface 420 |
| 24 | sphere | -57.6041 | -9.5017 | 1.5607691 | patent surface 421 |
| 25 | sphere | -920.0489 | -0.4015 | air | patent surface 422 |
| 26 | sphere | -98.133 | -11.2929 | 1.5607691 | patent surface 423 |
| 27 | sphere | -316.5883 | -2.0022 | air | patent surface 424 |
| 28 | sphere | -92.5216 | -5.9018 | 1.5607691 | patent surface 425 |
| 29 | sphere | 502.4227 | -0.5 | air | patent surface 426 |
| 30 | sphere | 274.9772 | -21.9375 | 1.5607691 | patent surface 427 |
| 31 | sphere | -768.7248 | -0.1933 | air | patent surface 428 |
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

- Signs: the patent gives the radii after the mirror as the light meets them there. Here they have
  the sign for one fixed direction, and so do the lens surfaces next to the mirror that are passed
  twice.
- Field: the patent gives a circular field of 13 mm diameter on the wafer. With the reduction of 4
  times that is 52 mm on the mask.
- The stop is at the mirror, as the text says.
- The beam splitter cube sends the light to the side. Its diagonal is drawn straight here, as in the
  table of the patent.
- Wavelength: the text speaks only of the ultraviolet band. The printed index 1.5607691 is that of
  fused silica at 193 nm, so 193 nm is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
