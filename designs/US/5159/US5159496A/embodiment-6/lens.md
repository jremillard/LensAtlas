# Rear half of a 1:1 lithography lens, 100 mm

- lens: US5159496A/embodiment-6
- source: US5159496A
- example: Embodiment 6, Table 6, in text.md
- type: lithography, lenses
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 20.3
- wavelength_um: 0.4358
- reading: program

## Description

Half of a lens by Dainippon Screen that copies the pattern of a mask at the same size with light of
two colors (435.8 and 404.7 nm). The patent prints only the half behind the stop. For the whole
lens, the same lenses stand in front of the stop as in a mirror. Light from infinity gives a sharp
picture behind this half.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the g line (435.8 nm). The table also gives it at the h line (404.7 nm), see
  text.md.

## System

- Object at infinity.
- Stop: 18.41 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.6 | 3 | 1.64209 | element 1 |
| 2 | -98 | 0.01 | air |  |
| 3 | -98.8 | 19.9 | 1.63316 | element 2 |
| 4 | -40.4 | 0.2 | air |  |
| 5 | -680 | 7 | 1.72944 | element 3 |
| 6 | -112 | 0.2 | air |  |
| 7 | infinity | 8 | 1.72944 | element 4 |
| 8 | -84 | 0.01 | air |  |
| 9 | -84 | 4 | 1.64209 | element 5 |
| 10 | -198.926 | 132.019076 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text after Table 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- F-number: the patent calls 6.3 the effective F-number. For this half alone with parallel light
  that is the usual one.
