# Reproduction lens, 8 elements, 48.57 mm, f/4

- lens: US5568325A/embodiment-2
- source: US5568325A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.57
- f_number: 4
- half_field_deg: not given
- magnification: -0.165
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system".
It has 8 elements with spherical surfaces only. The focal length is 48.57 mm at f/4. It is used at a
magnification of -0.165.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 313.8498 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.435 | 4.14 | 1.80642 / 35 | element 1 |
| 2 | 72.312 | 0.18 | air |  |
| 3 | 14.953 | 4.53 | 1.62286 / 60.3 | element 2 |
| 4 | 79.475 | 1.5 | 1.74618 / 28.3 | element 3 |
| 5 | 10.29 | 5.94 | air |  |
| 6 | infinity | 1.23 | 1.79177 / 26.2 | element 4 |
| 7 | 9.652 | 3.56 | 1.79192 / 25.7 | element 5 |
| 8 | infinity | 6.68 | air |  |
| 9 | -12.363 | 1.5 | 1.67766 / 32.1 | element 6 |
| 10 | -49.656 | 4.01 | 1.74679 / 49.3 | element 7 |
| 11 | -16.771 | 0.1 | air |  |
| 12 | -634.527 | 4.66 | 1.72341 / 50.2 | element 8 |
| 13 | -31.67 | 32.15173 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.57 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.165 but no object distance. The object distance and the
  last thickness are calculated from it.
- Field: the patent prints an image height of 18.74 mm.
