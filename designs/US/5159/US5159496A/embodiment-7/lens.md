# Lithography lens, 1:1, 100 mm

- lens: US5159496A/embodiment-7
- source: US5159496A
- example: Embodiment 7, Table 7, in text.md
- type: lithography, lenses
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 8.4
- magnification: -1
- wavelength_um: 0.4047
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask at the same size with light of three
colors (435.8, 404.7 and 365.0 nm). Four bent lenses of special glass around the stop keep the
colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the h line (404.7 nm). The table also gives it at the g line (435.8 nm) and the i
  line (365.0 nm), see text.md.

## System

- Object at a distance of 120.442 from surface 1.
- Stop: 11.76 behind surface 8, the middle of the space.
- Numerical aperture at the object 0.0625.
- Half field: 8.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.6 | 1.4 | 1.54695 | element 1 |
| 2 | 42.94 | 5.9 | 1.5072 | element 2 |
| 3 | -505.88 | 0.1 | air |  |
| 4 | 39.41 | 4.77 | 1.5072 | element 3 |
| 5 | 149.4 | 0.1 | air |  |
| 6 | 39.06 | 10 | 1.58258 | element 4 |
| 7 | 105.88 | 10 | 1.54695 | element 5 |
| 8 | 19.41 | 23.52 | air |  |
| 9 | -19.41 | 10 | 1.54695 | element 6 |
| 10 | -105.88 | 10 | 1.58258 | element 7 |
| 11 | -39.06 | 0.1 | air |  |
| 12 | -149.4 | 4.77 | 1.5072 | element 8 |
| 13 | -39.41 | 0.1 | air |  |
| 14 | 505.88 | 5.9 | 1.5072 | element 9 |
| 15 | -42.94 | 1.4 | 1.54695 | element 10 |
| 16 | -123.6 | 120.442 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text after Table 7 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints an effective F-number of 8. That is the cone at the image, so the
  numerical aperture is 1 / (2 x 8) there.
- Object distance: calculated from the printed magnification, like the distance of the image.
