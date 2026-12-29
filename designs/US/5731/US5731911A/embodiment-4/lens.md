# Reproduction lens, 8 elements, 143 to 134.1 mm, f/10.8 to 10.1

- lens: US5731911A/embodiment-4
- source: US5731911A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 143 to 134.1
- f_number: 10.8 to 10.1
- half_field_deg: not given
- magnification: -0.1471 to -0.1333
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 143 to 134.1 mm at f/10.8 to 10.1. It is used at a
magnification of -0.1471 to -0.1333. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d7 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 143 | 10.8 | not given | 1255.248 | -0.1471 | 2.3 | 8.56 | 40 | 2.990288 |
| 2 | 134.1 | 10.1 | not given | 1256.026 | -0.1333 | 7.6 | 8.38 | 34.9 | 3.029379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.07 | 3.16 | 1.6057 / 37.8 | element 1 |
| 2 | -143.75 | 1.99 | 1.85 / 40 | element 2 |
| 3 | 21.45 | 1.3 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 22.14 | 5.44 | 1.5182 / 59 | element 3 |
| 6 | -26.76 | 2.5 | 1.8467 / 23.8 | element 4 |
| 7 | -51.25 | d7 | air |  |
| 8 | 30.54 | 5.37 | 1.5927 / 35.5 | element 5 |
| 9 | -19.22 | 3.6 | 1.85 / 40 | element 6 |
| 10 | 37.23 | 23.48 | air |  |
| 11 | -15.99 | 2.59 | 1.7725 / 49.8 | element 7 |
| 12 | -65.13 | 7.57 | air |  |
| 13 | 174.4 | 6.84 | 1.6734 / 29.3 | element 8 |
| 14 | -71.12 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 143 | mm | 0.572 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 134.1 | mm | 0.536 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.14705882352941177 and -0.13333333333333333 but no object
  distance. The object distance and the last thickness are calculated from it.
