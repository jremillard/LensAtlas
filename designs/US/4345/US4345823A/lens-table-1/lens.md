# Reproduction lens, 6 elements, 100 mm, f/4.5

- lens: US4345823A/lens-table-1
- source: US4345823A
- example: Lens table 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A reproduction lens by Kabushiki Kaisha Ricoh from the patent "Reproduction lens having a six group
six element composition a large vignetting factor and a compact size". It has 6 elements with
spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of 22.4 degrees, at
a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 184.471334 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.997 | 5.519 | 1.72 / 43.7 | element 1 |
| 2 | 119.987 | 0.064 | air |  |
| 3 | 129.506 | 3.56 | 1.64769 / 33.8 | element 2 |
| 4 | 20.733 | 2.4 | air |  |
| 5 | 31.998 | 2.88 | 1.6935 / 50.8 | element 3 |
| 6 | 50.194 | 2.4 | air |  |
| 7 | infinity | 2.4 | air | stop |
| 8 | -50.194 | 2.88 | 1.6935 / 50.8 | element 4 |
| 9 | -31.998 | 2.4 | air |  |
| 10 | -20.733 | 3.56 | 1.64769 / 33.8 | element 5 |
| 11 | -129.506 | 0.064 | air |  |
| 12 | -119.987 | 5.519 | 1.72 / 43.7 | element 6 |
| 13 | -26.997 | 184.471334 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Lens table 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent does not print the object distance. It was calculated from the printed magnification of
  1.
