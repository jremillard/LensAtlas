# Telephoto lens, 10 elements, 351.85 to 390 mm, f/4

- lens: US4518229A/embodiment-2
- source: US4518229A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 351.85 to 390
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
10 elements with spherical surfaces only. The focal length is 390 mm at f/4. A small group inside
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
| 1 | 390 | infinity | 4 | 5.023 | 16.119 | 157.1549 |
| 2 | 351.85 | 4162.89 | not given | 16.154 | 4.988 | 157.1541 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.455 | 15.001 | 1.4952 / 79.74 | element 1 |
| 2 | -393.218 | 0.54 | air |  |
| 3 | 163.41 | 15 | 1.4952 / 79.74 | element 2 |
| 4 | -1234.902 | 3 | air |  |
| 5 | -489.893 | 4 | 1.721 / 33.4 | element 3 |
| 6 | 345.051 | 89.721 | air |  |
| 7 | -104.848 | 2 | 1.6935 / 50.29 | element 4 |
| 8 | -179.807 | 2.051 | air |  |
| 9 | 968.373 | 5 | 1.5168 / 64.12 | element 5 |
| 10 | -138.949 | d10 | air |  |
| 11 | -1249.828 | 6.5 | 1.70055 / 30.11 | element 6 |
| 12 | -71.112 | 1.5 | 1.62041 / 60.29 | element 7 |
| 13 | 268.642 | 4 | air |  |
| 14 | -309.437 | 2 | 1.5725 / 57.54 | element 8 |
| 15 | 90.779 | d15 | air |  |
| 16 | 2039.775 | 2 | 1.6727 / 32.22 | element 9 |
| 17 | 98.535 | 6.5 | 1.60311 / 60.74 | element 10 |
| 18 | -115.864 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near setting is for an object 4.5 m from the film. The patent prints how far the focusing
  group moves. The object distance from surface 1 was calculated. The image then lies at the same
  place as for far objects to 0.01 mm.
- The text of the patent lost some digits at the ends of lines, such as "  .600" for 1.600. They
  were restored; the printed focal length and the near setting confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
