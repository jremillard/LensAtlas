# Reproduction lens, 6 elements, 154.08 to 154.68 mm, f/5.5

- lens: US4997265A/embodiment-12
- source: US4997265A
- example: Embodiment 12, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 154.08 to 154.68
- f_number: 5.5
- half_field_deg: 14.3
- magnification: -2.8 to -0.36
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 154.08 to 154.68 mm
at f/5.5, with a half field of 14.3 degrees. It is used at a magnification of -2.8 to -0.36. The
table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 154.08 | 5.5 | 14.3 | 179.2496 | -2.8 | 9.221 | 4.579 | 7.93 | 5.87 | 568.1585 |
| 2 | 177.18 | 6 | 15.6 | 237.7262 | -2 | 4.684 | 9.116 | 10.606 | 3.194 | 509.6775 |
| 3 | 200 | 6.5 | 20.4 | 373.7042 | -1 | 1.05 | 12.75 | 12.75 | 1.05 | 373.7042 |
| 4 | 177.18 | 6 | 15.6 | 509.6775 | -0.5 | 3.194 | 10.606 | 9.116 | 4.684 | 237.7262 |
| 5 | 154.68 | 5.5 | 14.3 | 566.8665 | -0.36 | 5.793 | 8.007 | 4.709 | 9.091 | 180.5458 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.34 | 3 | 1.56732 / 42.8 | element 1 |
| 2 | -1857.9 | d2 | air |  |
| 3 | 197.474 | 10.55 | 1.72 / 50.3 | element 2 |
| 4 | -71.494 | d4 | air |  |
| 5 | -49.16 | 9.48 | 1.76182 / 26.6 | element 3 |
| 6 | -65.435 | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 65.435 | 9.48 | 1.76182 / 26.6 | element 4 |
| 9 | 49.16 | d9 | air |  |
| 10 | 71.494 | 10.55 | 1.72 / 50.3 | element 5 |
| 11 | -197.474 | d11 | air |  |
| 12 | 1857.9 | 3 | 1.56732 / 42.8 | element 6 |
| 13 | 62.34 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 154.08 | mm | 0.616 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 177.18 | mm | 0.709 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | lens table of Embodiment 12 in text.md |
| f_4 | focal length | position 4 | 177.18 | mm | 0.709 | printed | lens table of Embodiment 12 in text.md |
| f_5 | focal length | position 5 | 154.68 | mm | 0.619 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2.8, 2, 1, 0.5, 0.36 without a sign and no object distance.
  The object distances and the last thickness are calculated from them.
