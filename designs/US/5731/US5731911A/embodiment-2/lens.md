# Reproduction lens, 9 elements, 147.5 to 120.7 mm, f/12.5 to 10.2

- lens: US5731911A/embodiment-2
- source: US5731911A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 147.5 to 120.7
- f_number: 12.5 to 10.2
- half_field_deg: not given
- magnification: -0.1471 to -0.1031
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 147.5 to 120.7 mm at f/12.5 to 10.2. It is used at a
magnification of -0.1471 to -0.1031. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 147.5 | 12.5 | not given | 1249.513 | -0.1471 | 0.1 | 2.11 | 40 | 5.239327 |
| 2 | 120.7 | 10.2 | not given | 1333.148 | -0.1031 | 16.11 | 1.66 | 24.45 | 4.151999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.79 | 3.07 | 1.6129 / 37 | element 1 |
| 2 | -135.05 | 1.23 | 1.85 / 40 | element 2 |
| 3 | 18.75 | 1.8 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 20.67 | 7.85 | 1.4565 / 90.8 | element 3 |
| 6 | -43.84 | 2.74 | 1.8467 / 23.8 | element 4 |
| 7 | -85.13 | 1.2 | air |  |
| 8 | 68.42 | 3 | 1.6968 / 55.5 | element 5 |
| 9 | 205.14 | d9 | air |  |
| 10 | 27.66 | 5.6 | 1.5927 / 35.5 | element 6 |
| 11 | -20.84 | 1.76 | 1.85 / 40 | element 7 |
| 12 | 35.87 | 19.5 | air |  |
| 13 | -14.67 | 9.26 | 1.7292 / 54.7 | element 8 |
| 14 | -46.96 | 12.8 | air |  |
| 15 | 172 | 11 | 1.7006 / 30.1 | element 9 |
| 16 | -185.77 | d16 | air |  |
| 17 | infinity | 3 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 147.5 | mm | 0.59 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 120.7 | mm | 0.483 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.14705882352941177 and -0.10309278350515465 but no object
  distance. The object distance and the last thickness are calculated from it.
