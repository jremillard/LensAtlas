# Catadioptric telephoto lens, by Minolta

- lens: US4264136A/embodiment-4
- source: US4264136A
- example: Embodiment 4, Table 4
- type: telephoto, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 4.1167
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
- Half field: 4.1167 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 48.806 | 2 | 1.5176/53.5 |  |
| 2 | sphere | 95.713 | 15.5 | air |  |
| 3 | sphere | -29.534 | 2 | 1.5168/64.1 |  |
| 4 | sphere | -50.139 | -2 | mirror | primary mirror, back of the lens |
| 5 | sphere | -29.534 | -13.8 | air |  |
| 6 | sphere | -19.865 | -1 | 1.5176/53.5 |  |
| 7 | sphere | -36.711 | 1 | mirror | secondary mirror, front of the lens |
| 8 | sphere | -19.865 | 14 | air |  |
| 9 | sphere | -12.984 | 0.5 | 1.7495/50.1 |  |
| 10 | sphere | 52.803 | 0.2 | air |  |
| 11 | sphere | 52.632 | 1 | 1.74/28.3 |  |
| 12 | sphere | -67.502 | 15.56935 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The size is for a focal length of 100.
- The patent prints f_R = 21.74 for the last lens group. It is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
