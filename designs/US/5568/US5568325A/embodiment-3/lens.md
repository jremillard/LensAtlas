# Reproduction lens, 8 elements, 49.49 mm, f/4

- lens: US5568325A/embodiment-3
- source: US5568325A
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.49
- f_number: 4
- half_field_deg: not given
- magnification: -0.165
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system".
It has 8 elements with spherical surfaces only. The focal length is 49.49 mm at f/4. It is used at a
magnification of -0.165.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 319.6551 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.387 | 4.14 | 1.80642 / 35 | element 1 |
| 2 | 77.965 | 0.18 | air |  |
| 3 | 14.93 | 4.79 | 1.66103 / 57.3 | element 2 |
| 4 | 113.734 | 1.5 | 1.76859 / 26.6 | element 3 |
| 5 | 10.35 | 5.96 | air |  |
| 6 | infinity | 2.86 | 1.81675 / 22.6 | element 4 |
| 7 | -10.722 | 1.23 | 1.81265 / 25.4 | element 5 |
| 8 | infinity | 8.17 | air |  |
| 9 | -13.012 | 1.5 | 1.69417 / 31.1 | element 6 |
| 10 | -73.798 | 4.48 | 1.77621 / 49.6 | element 7 |
| 11 | -17.645 | 0.1 | air |  |
| 12 | 393.426 | 4.66 | 1.68082 / 55.3 | element 8 |
| 13 | -37.418 | 29.79499 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.49 | mm | 0.198 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.165 but no object distance. The object distance and the
  last thickness are calculated from it.
- Field: the patent prints an image height of 18.74 mm.
