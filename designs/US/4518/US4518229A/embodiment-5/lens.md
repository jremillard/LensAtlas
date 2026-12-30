# Telephoto lens, 9 elements, 345.38 to 390 mm, f/4

- lens: US4518229A/embodiment-5
- source: US4518229A
- example: Embodiment 5 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 345.38 to 390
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

| position | focal length | object distance | F-number | d10 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 390 | infinity | 4 | 9.023 | 16.119 | 136.55 |
| 2 | 345.38 | 4185.495 | not given | 20.847 | 4.295 | 136.5485 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.454 | 15.001 | 1.4952 / 79.74 | element 1 |
| 2 | -455.064 | 0.54 | air |  |
| 3 | 137.385 | 15 | 1.4952 / 79.74 | element 2 |
| 4 | -1415.648 | 3 | air |  |
| 5 | -662.111 | 4 | 1.721 / 33.4 | element 3 |
| 6 | 272.436 | 89.721 | air |  |
| 7 | -103.908 | 2 | 1.6935 / 50.29 | element 4 |
| 8 | -200.975 | 2.051 | air |  |
| 9 | -2014.3 | 5 | 1.5168 / 64.12 | element 5 |
| 10 | -127.895 | d10 | air |  |
| 11 | -220.81 | 6 | 1.7557 / 27.21 | element 6 |
| 12 | -61.966 | 2 | 1.61762 / 52.7 | element 7 |
| 13 | 70.849 | d13 | air |  |
| 14 | infinity | 2 | 1.6727 / 32.22 | element 8 |
| 15 | 167.291 | 6.5 | 1.60311 / 60.74 | element 9 |
| 16 | -122.822 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near setting is for an object 4.5 m from the film. The patent prints how far the focusing
  group moves. The object distance from surface 1 was calculated. The image then lies at the same
  place as for far objects to 0.01 mm.
- The text of the patent lost some digits at the ends of lines, such as "  .600" for 1.600. They
  were restored; the printed focal length and the near setting confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
