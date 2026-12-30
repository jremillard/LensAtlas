# Telephoto lens, 9 elements, 349.99 to 390 mm, f/4

- lens: US4518229A/embodiment-6
- source: US4518229A
- example: Embodiment 6 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 349.99 to 390
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
9 elements with spherical surfaces only. The focal length is 390 mm at f/4. A small group inside the
lens moves for focusing. The table gives two settings, far and near.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d9 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 390 | infinity | 4 | 6.706 | 18.013 | 153.381 |
| 2 | 349.99 | 4170.039 | not given | 19.003 | 5.716 | 153.3817 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.271 | 18 | 1.4952 / 79.74 | element 1 |
| 2 | -200.424 | 9.121 | air |  |
| 3 | -179.715 | 3 | 1.74 / 31.72 | element 2 |
| 4 | -818.605 | 0.934 | air |  |
| 5 | 183.561 | 12 | 1.4952 / 79.74 | element 3 |
| 6 | 2531.516 | 85.426 | air |  |
| 7 | -90.711 | 2.054 | 1.58913 / 61.11 | element 4 |
| 8 | -1286.106 | 5 | 1.66998 / 39.23 | element 5 |
| 9 | -101.918 | d9 | air |  |
| 10 | -401.027 | 5.622 | 1.7557 / 27.21 | element 6 |
| 11 | -112.549 | 1 | air |  |
| 12 | -124.334 | 2.2 | 1.713 / 53.93 | element 7 |
| 13 | 87.908 | d13 | air |  |
| 14 | 883.657 | 2.004 | 1.66446 / 35.84 | element 8 |
| 15 | 97.369 | 5.5 | 1.58913 / 61.11 | element 9 |
| 16 | -137.676 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near setting is for an object 4.5 m from the film. The patent prints how far the focusing
  group moves. The object distance from surface 1 was calculated. The image then lies at the same
  place as for far objects to 0.01 mm.
- The text of the patent lost some digits at the ends of lines, such as "  .600" for 1.600. They
  were restored; the printed focal length and the near setting confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
