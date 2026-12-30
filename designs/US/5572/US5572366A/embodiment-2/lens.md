# Reproduction lens, 8 elements, 263.86 to 233.36 mm

- lens: US5572366A/embodiment-2
- source: US5572366A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 263.86 to 233.36
- f_number: not given
- half_field_deg: not given
- magnification: -1 to -0.5
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable power optical
system for copying machine". It has 8 elements with spherical surfaces only. The focal length is
263.86 to 233.36 mm. It is used at a magnification of -1 to -0.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 263.86 | not given | not given | 499.8002 | -1 | 2 | 3.78 | 495.8415 |
| 2 | 233.36 | not given | not given | 315.751 | -2 | 12.9 | 19.04 | 653.6862 |
| 3 | 233.36 | not given | not given | 653.6191 | -0.5 | 19.09 | 12.84 | 315.8829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.346 | 2.8 | 1.51825 / 64.1 | element 1 |
| 2 | -272.652 | d2 | air |  |
| 3 | 81.197 | 10.16 | 1.66152 / 50.9 | element 2 |
| 4 | -161.842 | 8.28 | air |  |
| 5 | -129.898 | 2.52 | 1.63004 / 35.7 | element 3 |
| 6 | 64.386 | 3.66 | air |  |
| 7 | 112.975 | 3.28 | 1.72794 / 38 | element 4 |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 1 | air | stop in the patent, stop |
| 10 | infinity | 3.28 | 1.72794 / 38 | 9 in the patent, element 5 |
| 11 | -112.975 | 3.66 | air | 10 in the patent |
| 12 | -64.386 | 2.52 | 1.63004 / 35.7 | 11 in the patent, element 6 |
| 13 | 129.898 | 8.28 | air | 12 in the patent |
| 14 | 161.842 | 10.16 | 1.66152 / 50.9 | 13 in the patent, element 7 |
| 15 | -81.197 | d15 | air | 14 in the patent |
| 16 | 272.652 | 2.8 | 1.51825 / 64.1 | 15 in the patent, element 8 |
| 17 | 107.346 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 263.86 | mm | 1.06 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 233.36 | mm | 0.933 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 233.36 | mm | 0.933 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -1, -2, -0.5 but no object distance. The object distance and
  the last thickness are calculated from it.
- Aperture: the patent prints effective F-numbers of 12.5, 17.2 and 8.6.
- Index: The text says that the refractive index is at the e line.
