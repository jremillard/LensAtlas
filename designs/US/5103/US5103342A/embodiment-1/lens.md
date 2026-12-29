# Lithography lens, two times smaller, 100 mm

- lens: US5103342A/embodiment-1
- source: US5103342A
- example: Embodiment 1, Table 1A, in text.md
- type: lithography, lenses
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 11.1
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask onto a wafer, at half the size. One
plane plate in the middle is swapped: with a cemented pair of glasses the lens is sharp in the light
that is used to line up the mask, with a single plate in the light of the exposure. The table has
the cemented pair (first structure).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 259.738 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.41538 | 6.480122 | 1.6935 / 53.3 | element 1 |
| 2 | 308.90689 | 0.1 | air |  |
| 3 | 34.60635 | 5.714502 | 1.7003 / 47.8 | element 2 |
| 4 | 72.67101 | 3.685353 | air |  |
| 5 | 143.71997 | 2.194718 | 1.68893 / 31.2 | element 3 |
| 6 | 23.23475 | 7.610805 | air |  |
| 7 | infinity | 3.489249 | 1.69895 / 30.1 | element 4 |
| 8 | 142.20425 | 2.326166 | 1.713 / 53.9 | element 5 |
| 9 | infinity | 15.867274 | air |  |
| 10 | -21.81461 | 3.333307 | 1.6935 / 53.3 | element 6 |
| 11 | -20.62952 | 2.099601 | air |  |
| 12 | -21.07478 | 6.774572 | 1.68893 / 31.2 | element 7 |
| 13 | -31.14837 | 0.183597 | air |  |
| 14 | 1984.65 | 4.725967 | 1.61272 / 58.6 | element 8 |
| 15 | -58.36856 | 99.867 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1A in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification 0.5, like the distance of the image.
  The patent prints it without a sign; the image is real, so it is upside down.
- The second structure (Table 1B) has a plane plate of one glass instead of the cemented pair and is
  the same for the d line otherwise.
