# Catadioptric telephoto lens, by Minolta

- lens: US4264136A/embodiment-3
- source: US4264136A
- example: Embodiment 3, Table 3
- type: telephoto, mirrors and lenses
- elements: 7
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
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 42.109 | 2 | 1.5168/64.1 |  |
| 2 | sphere | 409.479 | 15.5 | air |  |
| 3 | sphere | -38.912 | 2 | 1.683/31.5 |  |
| 4 | sphere | -67.502 | -2 | mirror | primary mirror, back of the lens |
| 5 | sphere | -38.912 | -14 | air |  |
| 6 | sphere | -24.806 | -1 | 1.7005/30.1 |  |
| 7 | sphere | -46.654 | 1 | mirror | secondary mirror, front of the lens |
| 8 | sphere | -24.806 | 13.4 | air |  |
| 9 | sphere | -12.738 | 0.6 | 1.5168/64.1 |  |
| 10 | sphere | -38.912 | 2 | 1.683/31.5 |  |
| 11 | sphere | -67.502 | 1 | air |  |
| 12 | sphere | -24.225 | 0.6 | 1.5168/64.1 |  |
| 13 | sphere | -41.271 | 14.59156 | air |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The size is for a focal length of 100.
- The patent prints f_R = 22.97 for the last lens group. It is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
