# Projection lens, 5 elements, 60.06 mm, f/5.6

- lens: US5278698A/embodiment-1
- source: US5278698A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.06
- f_number: 5.6
- half_field_deg: not given
- magnification: -0.05
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements with spherical surfaces only. The focal length is 60.06 mm at f/5.6. It is
used at a magnification of -0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1179.121 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.481 | 3 | 1.7725 / 49.6 | element 1 |
| 2 | 33.002 | 40.545 | air |  |
| 3 | -86.986 | 3 | 1.7725 / 49.6 | element 2 |
| 4 | 66.146 | 6.013 | air |  |
| 5 | 130.735 | 5.573 | 1.62004 / 36.3 | element 3 |
| 6 | -42.809 | 67.003 | air |  |
| 7 | 127.838 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 47.479 | 0.876 | air |  |
| 9 | 48.836 | 9 | 1.51633 / 64.1 | element 5 |
| 10 | -55.663 | 169.9793 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.06 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.05 but no object distance. The object distance and the last
  thickness are calculated from it.
- Image: the patent prints fb = 169.98 mm. The last thickness calculated from the magnification is
  the same within 0.01 mm.
