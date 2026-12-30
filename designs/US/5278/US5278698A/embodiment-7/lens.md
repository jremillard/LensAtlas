# Projection lens, 6 elements, 42.03 mm, f/4.8

- lens: US5278698A/embodiment-7
- source: US5278698A
- example: Embodiment 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 42.03
- f_number: 4.8
- half_field_deg: not given
- magnification: -0.05
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 6 elements and 2 aspheric surfaces. The focal length is 42.03 mm at f/4.8. It is used
at a magnification of -0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 811.0715 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.336 | 3 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 36.603 | 33.144 | air | asphere |
| 3 | -462.615 | 4 | 1.7859 / 44.2 | element 2 |
| 4 | 61.106 | 2.236 | air |  |
| 5 | -170.162 | 4.882 | 1.7552 / 27.5 | element 3 |
| 6 | -41.891 | 66.662 | air |  |
| 7 | -220.967 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 80.924 | 1.506 | air |  |
| 9 | 103.522 | 6.484 | 1.51633 / 64.1 | element 5 |
| 10 | -59.681 | 0 | air |  |
| 11 | 178.571 | 7.205 | 1.51633 / 64.1 | element 6 |
| 12 | -56.225 | 119.9501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.3893 | -1.637E-06 | 7.665E-10 |
| 2 | 0 | 2E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.03 | mm | 0.168 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.05 but no object distance. The object distance and the last
  thickness are calculated from it.
- Image: the patent prints fb = 119.95 mm. The last thickness calculated from the magnification is
  the same within 0.01 mm.
