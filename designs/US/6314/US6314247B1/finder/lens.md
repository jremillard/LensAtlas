# Reflex camera finder with Porro prism, relay lens and eyepiece, 11 elements

- lens: US6314247B1/finder
- source: US6314247B1
- example: Finder table in text.md
- type: eyepiece
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -58.58
- wavelength_um: 0.5876
- reading: AI

## Description

The finder of a reflex camera with an electronic recording medium by Asahi (Pentax) from the patent
"View finder device having compact structure". Field lens, prism, a first lens, a relay lens that
makes a second picture inside the erecting prism, and an eyepiece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.05
  at the object for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves for the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.5 | 1.80518 / 24.5 | element 1 |
| 2 | -78 | 0.1 | air |  |
| 3 | infinity | 100 | 1.7725 / 49.6 | Porro prism, drawn straight |
| 4 | infinity | 0.1 | air |  |
| 5 | 38.13 | 5.7 | 1.744 / 44.8 | element 2 |
| 6 | -43 | 0.8 | 1.80518 / 25.4 | element 3 |
| 7 | 320 | 21.91 | air |  |
| 8 | -7.6 | 1.2 | 1.80518 / 24.5 | element 4 |
| 9 | 21.27 | 7.1 | 1.55963 / 61.2 | element 5 |
| 10 | -14.79 | 0.58 | air |  |
| 11 | -39.01 | 3.02 | 1.7859 / 44.2 | element 6 |
| 12 | -18 | 0.24 | air |  |
| 13 | 59.2 | 2.8 | 1.717 / 47.9 | element 7 |
| 14 | -30.39 | 1 | air |  |
| 15 | infinity | 49.71 | 1.51633 / 64.1 | erecting prism, drawn straight |
| 16 | infinity | 0.9 | air |  |
| 17 | infinity | 29.72 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 18 | infinity | 1.02 | air |  |
| 19 | 94.43 | 3.2 | 1.8061 / 40.9 | element 8 |
| 20 | -52.2 | 0.24 | air |  |
| 21 | 27 | 3.65 | 1.744 / 44.8 | element 9 |
| 22 | 1430.84 | 0.24 | air |  |
| 23 | 21.95 | 3.89 | 1.6228 / 57 | element 10 |
| 24 | 54.4 | 1.2 | 1.80518 / 25.4 | element 11 |
| 25 | 20.14 | 15 | air | to the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| object_distance | distance of the focusing screen in front of surface 1 |  | 1.6 | mm | 0.01 | printed | surface 1 of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface numbers here are one less than in the patent, whose surface 1 is the focusing screen.
- The prisms are drawn straight, with the length of the light path in the glass.
- The light leaves for the eye with -0.97 dioptre (calculated); such finders are usually set to -1.
  The distance of the eye is not printed; the last thickness of 15 mm is only for drawings.
- The table was read by an AI from the text of the patent and traced before it was taken.
