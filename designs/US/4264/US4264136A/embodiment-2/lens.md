# Catadioptric telephoto lens, by Minolta

- lens: US4264136A/embodiment-2
- source: US4264136A
- example: Embodiment 2, Table 2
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
| 1 | sphere | 60.572 | 2 | 1.5176/53.5 |  |
| 2 | sphere | 173.817 | 15.6 | air |  |
| 3 | sphere | -29.825 | 1.6 | 1.5168/64.1 |  |
| 4 | sphere | -51.174 | -1.6 | mirror | primary mirror, back of the lens |
| 5 | sphere | -29.825 | -13.6 | air |  |
| 6 | sphere | -19.373 | -1 | 1.5168/64.1 |  |
| 7 | sphere | -36.927 | 1 | mirror | secondary mirror, front of the lens |
| 8 | sphere | -19.373 | 13.6 | air |  |
| 9 | sphere | -29.825 | 1.6 | 1.5168/64.1 |  |
| 10 | sphere | -51.174 | 1.2 | air |  |
| 11 | sphere | -13.015 | 0.56 | 1.5168/64.1 |  |
| 12 | sphere | 266.647 | 0.76 | 1.74/28.3 |  |
| 13 | sphere | -77.979 | 17.03258 | air |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints N_5 = 11.7400 with the Abbe number 28.3. This is 1.7400, as in
  embodiment 4.
- The size is for a focal length of 100.
- The patent prints f_R = -27.15 for the last lens group. It is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
