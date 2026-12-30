# Reproduction lens, 5 elements, 21.4 mm, f/3.5

- lens: US5153779A/embodiment-2
- source: US5153779A
- example: Embodiment 2 in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.4
- f_number: 3.5
- half_field_deg: 30
- magnification: -0.088
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Ricoh Co., Ltd. from the patent "Lens for reading original". It has 5
elements with spherical surfaces only. The focal length is 21.4 mm at f/3.5, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 251.3309 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.705 | 0.8 | 1.51728 / 69.56 | element 1 |
| 2 | 9.702 | 7.824 | air |  |
| 3 | 15.891 | 10 | 1.883 / 40.78 | element 2 |
| 4 | -97.773 | 0.198 | air |  |
| 5 | -34.075 | 4.142 | 1.84666 / 23.89 | element 3 |
| 6 | 17.532 | 1.231 | air |  |
| 7 | -543.236 | 2.198 | 1.67 / 57.33 | element 4 |
| 8 | -12.552 | 0.05 | air |  |
| 9 | 17.436 | 8.172 | 1.755 / 52.33 | element 5 |
| 10 | 19.501 | 15.167 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | filter or cover plate |
| 12 | infinity | 1.155051 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.4 | mm | 0.0856 | printed | Embodiment 2 in text.md |
| f_g1 | focal length, surfaces 1 to 2 |  | -32.38 | mm | 0.1295 | printed | lens table of Embodiment 2 in text.md |
| f_g2 | focal length, surfaces 3 to 8 |  | 22.28 | mm | 0.0891 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints of the patent text are corrected here: the radius of surface 2 is 9.702, the patent
  text has 9.072; the radius of surface 9 is 17.436, the patent text has 17.346. The first one gives
  the printed focal lengths of the parts (f1 = -1.513 f, surfaces 3 to 8 = 1.041 f) exactly. With
  the second one the printed focal length of the whole lens follows, and the image falls 0.7 in
  front of the cover glass surface as in the other examples.
- The object distance is calculated from the printed magnification of 0.088.
- The table was read by an AI from the text of the patent and traced before it was taken.
