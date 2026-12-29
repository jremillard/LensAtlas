# Lithography lens, two times smaller, 100 mm

- lens: US5159496A/embodiment-10
- source: US5159496A
- example: Embodiment 10, Table 10, in text.md
- type: lithography, lenses
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 12.8
- magnification: -0.5
- wavelength_um: 0.4047
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask at half the size with light of three
colors (435.8, 404.7 and 365.0 nm). Four bent lenses of special glass around the stop keep the
colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the h line (404.7 nm). The table also gives it at the g line (435.8 nm) and the i
  line (365.0 nm), see text.md.

## System

- Object at a distance of 228.997 from surface 1.
- Stop: 12.05 behind surface 8, the middle of the space.
- Numerical aperture at the object 0.04464.
- Half field: 12.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.9 | 1.54697 | element 1 |
| 2 | 34.7 | 8.5 | 1.58258 | element 2 |
| 3 | 148 | 0.1 | air |  |
| 4 | 57 | 4.1 | 1.58258 | element 3 |
| 5 | 113 | 0.1 | air |  |
| 6 | 38.7 | 10 | 1.58258 | element 4 |
| 7 | 337 | 5.7 | 1.54697 | element 5 |
| 8 | 21 | 24.1 | air |  |
| 9 | -24.2 | 3 | 1.57114 | element 6 |
| 10 | -53.4 | 13 | 1.58258 | element 7 |
| 11 | -18 | 3.1 | 1.54697 | element 8 |
| 12 | -45.2 | 0.1 | air |  |
| 13 | -270 | 4.3 | 1.58258 | element 9 |
| 14 | -56.7 | 0.1 | air |  |
| 15 | -470 | 3.9 | 1.58258 | element 10 |
| 16 | -97 | 95.5243 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text after Table 10 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints an effective F-number of 5.6. That is the cone at the image, so the
  numerical aperture is 1 / (2 x 5.6) there and half of it at the object.
- Object distance: calculated from the printed magnification, like the distance of the image.
