# Lithography lens, two times smaller, 100 mm

- lens: US5159496A/embodiment-11
- source: US5159496A
- example: Embodiment 11, Table 11, in text.md
- type: lithography, lenses
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 13
- magnification: -0.5
- wavelength_um: 0.4358
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask at half the size with light of three
colors (435.8, 404.7 and 546.1 nm). Four bent lenses of special glass around the stop keep the
colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the g line (435.8 nm). The table also gives it at the e line (546.1 nm) and the h
  line (404.7 nm), see text.md.

## System

- Object at a distance of 232.623 from surface 1.
- Stop: 12 behind surface 8, the middle of the space.
- Numerical aperture at the object 0.04464.
- Half field: 13 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6 | 1.9 | 1.54221 | element 1 |
| 2 | 32.3 | 7.8 | 1.57899 | element 2 |
| 3 | 116 | 0.1 | air |  |
| 4 | 55.6 | 4.7 | 1.57899 | element 3 |
| 5 | 106 | 0.1 | air |  |
| 6 | 36 | 9.5 | 1.57899 | element 4 |
| 7 | 720 | 3.7 | 1.54221 | element 5 |
| 8 | 20.4 | 24 | air |  |
| 9 | -23.8 | 3.3 | 1.56508 | element 6 |
| 10 | -86 | 13 | 1.57899 | element 7 |
| 11 | -18.4 | 2.8 | 1.54221 | element 8 |
| 12 | -43.8 | 0.1 | air |  |
| 13 | -260 | 4.6 | 1.57899 | element 9 |
| 14 | -58.3 | 0.1 | air |  |
| 15 | -261 | 3.7 | 1.57899 | element 10 |
| 16 | -86.6 | 99.1935 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text after Table 11 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints an effective F-number of 5.6. That is the cone at the image, so the
  numerical aperture is 1 / (2 x 5.6) there and half of it at the object.
- Object distance: calculated from the printed magnification, like the distance of the image.
