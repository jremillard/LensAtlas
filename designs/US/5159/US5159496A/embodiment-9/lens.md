# Lithography lens, 1:1, 100 mm

- lens: US5159496A/embodiment-9
- source: US5159496A
- example: Embodiment 9, Table 9, in text.md
- type: lithography, lenses
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 8.5
- magnification: -1
- wavelength_um: 0.4358
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask at the same size with light of three
colors (435.8, 404.7 and 546.1 nm). Four bent lenses of special glass around the stop keep the
colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the g line (435.8 nm). The table also gives it at the e line (546.1 nm) and the h
  line (404.7 nm), see text.md.

## System

- Object at a distance of 137.347 from surface 1.
- Stop: 14 behind surface 8, the middle of the space.
- Numerical aperture at the object 0.05556.
- Half field: 8.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.85 | 4.22 | 1.50526 | element 1 |
| 2 | 431.24 | 0.12 | air |  |
| 3 | 58.5 | 4.22 | 1.50526 | element 2 |
| 4 | 431.24 | 0.12 | air |  |
| 5 | 30.22 | 2.41 | 1.56508 | element 3 |
| 6 | 19.9 | 12.67 | 1.57899 | element 4 |
| 7 | 105.55 | 1.8 | 1.54221 | element 5 |
| 8 | 19.66 | 28 | air |  |
| 9 | -19.66 | 1.8 | 1.54221 | element 6 |
| 10 | -105.55 | 12.67 | 1.57899 | element 7 |
| 11 | -19.9 | 2.41 | 1.56508 | element 8 |
| 12 | -30.22 | 0.12 | air |  |
| 13 | -431.24 | 4.22 | 1.50526 | element 9 |
| 14 | -58.5 | 0.12 | air |  |
| 15 | -431.24 | 4.22 | 1.50526 | element 10 |
| 16 | -165.85 | 137.188 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text after Table 9 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints an effective F-number of 9. That is the cone at the image, so the
  numerical aperture is 1 / (2 x 9) there.
- Object distance: calculated from the printed magnification, like the distance of the image.
- The patent prints -165.85 for the last radius, but 164.85 for the first one. All other surfaces
  are mirror images, so one of the two is probably a misprint. Both stand as printed.
