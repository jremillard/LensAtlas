# Catadioptric telephoto lens, by Minolta

- lens: US4264136A/embodiment-1
- source: US4264136A
- example: Embodiment 1, Table 1
- type: telephoto, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 4.8333
- wavelength_um: 0.5876
- reading: AI

## Description

A compact mirror telephoto lens for cameras, by Minolta, from the patent "Catadioptric lens system".
Both mirrors are on the back sides of lenses, as seen by the light, so the light passes each of
these lenses twice. The last lenses sit in the middle of the primary mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 4.8333 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 39.947 | 2 | 1.5168/64.1 |  |
| 2 | sphere | 275.478 | 16 | air |  |
| 3 | sphere | -42.286 | 1.6 | 1.7005/30.1 |  |
| 4 | sphere | -76.274 | -1.6 | mirror | primary mirror, back of the lens |
| 5 | sphere | -42.286 | -14 | air |  |
| 6 | sphere | -30.214 | -1 | 1.7005/30.1 |  |
| 7 | sphere | -61.263 | 1 | mirror | secondary mirror, front of the lens |
| 8 | sphere | -30.214 | 13.4 | air |  |
| 9 | sphere | -14.924 | 0.6 | 1.5168/64.1 |  |
| 10 | sphere | -42.286 | 1.6 | 1.7005/30.1 |  |
| 11 | sphere | -76.274 | 22.14658 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The size is for a focal length of 100.
- The patent prints f_R = -34.03 for the last lens group. It is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
