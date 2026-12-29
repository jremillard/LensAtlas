# Projection lens, 5 elements, 60.05 mm, f/5.6

- lens: US5278698A/embodiment-2
- source: US5278698A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.05
- f_number: 5.6
- half_field_deg: not given
- magnification: -0.05
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements with spherical surfaces only. The focal length is 60.05 mm at f/5.6. It is
used at a magnification of -0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1184.436 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.133 | 3 | 1.7725 / 49.6 | element 1 |
| 2 | 29.618 | 4.66 | air |  |
| 3 | 136.918 | 3 | 1.7859 / 44.2 | element 2 |
| 4 | 40.106 | 32.379 | air |  |
| 5 | 207.755 | 4.542 | 1.54814 / 45.8 | element 3 |
| 6 | -50.975 | 71.416 | air |  |
| 7 | 113.485 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 43.393 | 2.029 | air |  |
| 9 | 48.166 | 9 | 1.51633 / 64.1 | element 5 |
| 10 | -57.863 | 120.0419 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.05 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.05 but no object distance. The object distance and the last
  thickness are calculated from it.
- Image: the patent prints fb = 120.04 mm. The last thickness calculated from the magnification is
  the same within 0.01 mm.
