# Telephoto lens, 10 elements, 262.32 to 295 mm, f/2.9

- lens: US4518229A/embodiment-1
- source: US4518229A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 262.32 to 295
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
10 elements with spherical surfaces only. The focal length is 295 mm at f/2.9. A small group inside
the lens moves for focusing. The table gives two settings, far and near.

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

| position | focal length | object distance | F-number | d10 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 295 | infinity | 2.9 | 6 | 17.752 | 96.00407 |
| 2 | 262.32 | 2736.121 | not given | 20.034 | 3.718 | 96.0029 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.089 | 16 | 1.4952 / 79.74 | element 1 |
| 2 | -627.884 | 0.4 | air |  |
| 3 | 131.298 | 14 | 1.4952 / 79.74 | element 2 |
| 4 | -624.664 | 2 | air |  |
| 5 | -553.063 | 3.5 | 1.74 / 31.72 | element 3 |
| 6 | 308.086 | 79.999 | air |  |
| 7 | -89.993 | 1.7 | 1.66608 / 47.95 | element 4 |
| 8 | -244.956 | 3.365 | air |  |
| 9 | 625.692 | 5.5 | 1.5168 / 64.12 | element 5 |
| 10 | -117.957 | d10 | air |  |
| 11 | -2515.849 | 5.5 | 1.70055 / 30.11 | element 6 |
| 12 | -65.332 | 1.5 | 1.58913 / 61.11 | element 7 |
| 13 | 377.26 | 2 | air |  |
| 14 | -264.75 | 1.059 | 1.6779 / 55.38 | element 8 |
| 15 | 65.867 | d15 | air |  |
| 16 | 370.006 | 1.6 | 1.64769 / 33.88 | element 9 |
| 17 | 78.943 | 6 | 1.60311 / 60.74 | element 10 |
| 18 | -90.781 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 295 | mm | 1.18 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near setting is for an object 3 m from the film. The patent prints how far the focusing group
  moves. The object distance from surface 1 was calculated. The image then lies at the same place as
  for far objects to 0.01 mm.
- The text of the patent lost some digits at the ends of lines, such as "  .600" for 1.600. They
  were restored; the printed focal length and the near setting confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
