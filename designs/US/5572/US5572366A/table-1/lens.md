# Reproduction lens, 7 elements, 263.98 to 233.47 mm

- lens: US5572366A/table-1
- source: US5572366A
- example: Table 1, in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 263.98 to 233.47
- f_number: not given
- half_field_deg: not given
- magnification: -1 to -0.5
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable power optical
system for copying machine". It has 7 elements with spherical surfaces only. The focal length is
263.98 to 233.47 mm. It is used at a magnification of -1 to -0.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 263.98 | not given | not given | 499.4978 | -1 | 2 | 3.08 | 497.0957 |
| 2 | 233.49 | not given | not given | 313.4727 | -2 | 13.9 | 17.36 | 656.9042 |
| 3 | 233.47 | not given | not given | 654.0172 | -0.5 | 18.85 | 12.44 | 316.3939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.46 | 2.8 | 1.51825 / 64.1 | element 1 |
| 2 | -272.5 | d2 | air |  |
| 3 | 81.262 | 10.15 | 1.66152 / 50.9 | element 2 |
| 4 | -161.88 | 8.15 | air |  |
| 5 | -130 | 3.42 | 1.63004 / 35.7 | element 3 |
| 6 | 64.35 | 4.01 | air |  |
| 7 | 113 | 7.6 | 1.72794 / 38 | element 4 |
| 8 | -113 | 4.01 | air |  |
| 9 | -64.35 | 3.42 | 1.63004 / 35.7 | element 5 |
| 10 | 130 | 8.15 | air |  |
| 11 | 161.88 | 10.15 | 1.66152 / 50.9 | element 6 |
| 12 | -81.262 | d12 | air |  |
| 13 | 272.5 | 2.8 | 1.51825 / 64.1 | element 7 |
| 14 | 107.46 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 263.98 | mm | 1.06 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 233.49 | mm | 0.934 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 233.47 | mm | 0.934 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -1, -2, -0.5 but no object distance. The object distance and
  the last thickness are calculated from it.
- Aperture: the patent prints effective F-numbers of 12.4, 17.1 and 8.6.
- Index: The text says that the refractive index is at the e line.
