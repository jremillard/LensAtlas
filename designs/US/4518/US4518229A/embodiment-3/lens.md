# Telephoto lens, 9 elements, 346.57 to 390 mm, f/4

- lens: US4518229A/embodiment-3
- source: US4518229A
- example: Embodiment 3 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 346.57 to 390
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

| position | focal length | object distance | F-number | d8 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 390 | infinity | 4 | 12 | 19 | 134.8511 |
| 2 | 346.57 | 4175.797 | not given | 24.744 | 6.256 | 134.8519 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.636 | 18 | 1.4952 / 79.74 | element 1 |
| 2 | -181.665 | 8.373 | air |  |
| 3 | -164.923 | 3 | 1.74 / 31.72 | element 2 |
| 4 | -531.909 | 0.884 | air |  |
| 5 | 180.628 | 12 | 1.4952 / 79.74 | element 3 |
| 6 | 1824.417 | 89.975 | air |  |
| 7 | -82.698 | 3.507 | 1.62041 / 60.29 | element 4 |
| 8 | -82.717 | d8 | air |  |
| 9 | 1030.014 | 6.712 | 1.71736 / 29.42 | element 5 |
| 10 | -69.228 | 1.568 | 1.61762 / 52.7 | element 6 |
| 11 | 281.867 | 4.858 | air |  |
| 12 | -496.327 | 1.971 | 1.6779 / 55.38 | element 7 |
| 13 | 78.661 | d13 | air |  |
| 14 | 216.109 | 2.004 | 1.66446 / 35.84 | element 8 |
| 15 | 57.186 | 5.5 | 1.58913 / 61.11 | element 9 |
| 16 | -184.928 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near setting is for an object 4.5 m from the film. The patent prints how far the focusing
  group moves. The object distance from surface 1 was calculated. The image then lies at the same
  place as for far objects to 0.01 mm.
- The text of the patent lost some digits at the ends of lines, such as "  .600" for 1.600. They
  were restored; the printed focal length and the near setting confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
