# Telephoto lens, 10 elements, 266.35 to 295 mm, f/2.9

- lens: US4518229A/embodiment-8
- source: US4518229A
- example: Embodiment 8 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 266.35 to 295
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
| 1 | 295 | infinity | 2.9 | 3 | 22 | 103.7088 |
| 2 | 266.35 | 2726.501 | not given | 14.76 | 10.24 | 103.7009 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.872 | 16 | 1.4952 / 79.74 | element 1 |
| 2 | -447.513 | 0.42 | air |  |
| 3 | 115.956 | 14.5 | 1.4952 / 79.74 | element 2 |
| 4 | -701.292 | 2.52 | air |  |
| 5 | -474.476 | 3.7 | 1.6815 / 36.64 | element 3 |
| 6 | 170.954 | 78 | air |  |
| 7 | -131.706 | 2.5 | 1.65446 / 33.86 | element 4 |
| 8 | -216.4 | 1.35 | air |  |
| 9 | 111.332 | 4 | 1.60311 / 60.74 | element 5 |
| 10 | 508.815 | d10 | air |  |
| 11 | -1256.8 | 6.5 | 1.71736 / 29.42 | element 6 |
| 12 | -65.525 | 1.85 | 1.60311 / 60.74 | element 7 |
| 13 | 366.046 | 3.15 | air |  |
| 14 | -228.633 | 1.7 | 1.67 / 57.07 | element 8 |
| 15 | 66.759 | d15 | air |  |
| 16 | 1084.8 | 7 | 1.60311 / 60.74 | element 9 |
| 17 | -42.017 | 1.6 | 1.65446 / 33.86 | element 10 |
| 18 | -79.965 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 295 | mm | 1.18 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near setting is for an object 3 m from the film. The patent prints how far the focusing group
  moves. The object distance from surface 1 was calculated. The image then lies at the same place as
  for far objects to 0.01 mm.
- The text of the patent lost some digits at the ends of lines, such as "  .600" for 1.600. They
  were restored; the printed focal length and the near setting confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
