# Reproduction lens, 8 elements, 82.6 to 81.45 mm, f/5.21 to 5.14

- lens: US5247394A/example-1
- source: US5247394A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 82.6 to 81.45
- f_number: 5.21 to 5.14
- half_field_deg: not given
- magnification: -0.214 to -0.143
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo K.K. from the patent "Reading zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 82.6 to 81.45 mm at f/5.21 to 5.14. It is
used at a magnification of -0.214 to -0.143. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 82.6 | 5.21 | not given | 414.7637 | -0.214 | 12.236 | 49.6698 |
| 2 | 82.02 | 5.18 | not given | 489.7701 | -0.178 | 10.169 | 48.40382 |
| 3 | 81.45 | 5.14 | not given | 598.771 | -0.143 | 8.11 | 47.23039 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.414 | 5 | 1.67003 / 47.3 | element 1 |
| 2 | 1072.816 | 0.475 | air |  |
| 3 | 25.215 | 8.418 | 1.72916 / 54.7 | element 2 |
| 4 | 42.346 | 3.708 | 1.72825 / 28.5 | element 3 |
| 5 | 19.441 | 24.339 | air |  |
| 6 | -15.057 | 2 | 1.64769 / 33.8 | element 4 |
| 7 | -41.046 | 4.422 | 1.744 / 44.8 | element 5 |
| 8 | -19.603 | 0.1 | air |  |
| 9 | 1727.175 | 4 | 1.58313 / 59.4 | element 6 |
| 10 | -65.135 | d10 | air |  |
| 11 | -216.331 | 2.5 | 1.76182 / 26.6 | element 7 |
| 12 | 89.267 | 2.784 | air |  |
| 13 | 99.749 | 7 | 1.7495 / 35.3 | element 8 |
| 14 | -99.749 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.6 | mm | 0.33 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 82.02 | mm | 0.328 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 81.45 | mm | 0.326 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.214, -0.178, -0.143 but no object distance. The object
  distance and the last thickness are calculated from it.
