# Reproduction lens, 9 elements, 50.17 mm, f/4

- lens: US5568325A/table-5
- source: US5568325A
- example: Table 5, in text.md
- type: reproduction lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 50.17
- f_number: 4
- half_field_deg: not given
- magnification: -0.165
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system".
It has 9 elements with spherical surfaces only. The focal length is 50.17 mm at f/4. It is used at a
magnification of -0.165.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 326.7284 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23 | 4.14 | 1.80642 / 35 | element 1 |
| 2 | 65.589 | 0.18 | air |  |
| 3 | 14.9 | 4.2 | 1.62287 / 60.3 | element 2 |
| 4 | 62.439 | 1.5 | 1.74618 / 28.3 | element 3 |
| 5 | 10.539 | 5.73 | air |  |
| 6 | infinity | 2 | 1.81264 / 25.4 | element 4 |
| 7 | -12 | 0.8 | 1.81265 / 25.4 | element 5 |
| 8 | 12 | 2 | 1.81264 / 25.4 | element 6 |
| 9 | infinity | 7.27 | air |  |
| 10 | -12.074 | 1.5 | 1.67158 / 33 | element 7 |
| 11 | -41.418 | 3.8 | 1.74679 / 49.3 | element 8 |
| 12 | -17 | 0.1 | air |  |
| 13 | -260 | 4.66 | 1.72341 / 50.2 | element 9 |
| 14 | -29.839 | 33.46361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.17 | mm | 0.201 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.165 but no object distance. The object distance and the
  last thickness are calculated from it.
- Field: the patent prints an image height of 18.74 mm.
