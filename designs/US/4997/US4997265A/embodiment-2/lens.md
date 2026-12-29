# Reproduction lens, 6 elements, 88.7 mm, f/7.4 to 7.3

- lens: US4997265A/embodiment-2
- source: US4997265A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 88.7
- f_number: 7.4 to 7.3
- half_field_deg: 17.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 88.7 mm at f/7.4 to
7.3, with a half field of 17.4 degrees. It is used at a magnification of -2 to -0.5. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d4 | d6 | d7 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 88.7 | 7.4 | 17.4 | 121.3483 | -2 | 1.42 | 4.116 | 0.185 | 0.358 | 4.527 | 0.964 | 256.622 |
| 2 | 100 | 8 | 19 | 188.9565 | -1 | 0.233 | 5.319 | 0.233 | 0.233 | 5.319 | 0.233 | 188.9565 |
| 3 | 88.7 | 7.3 | 17.4 | 256.622 | -0.5 | 0.964 | 4.527 | 0.358 | 0.185 | 4.116 | 1.42 | 121.3483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.307 | 1.863 | 1.5927 / 35.3 | element 1 |
| 2 | 632.415 | d2 | air |  |
| 3 | 64.66 | 5.822 | 1.67003 / 47.3 | element 2 |
| 4 | -29.266 | d4 | air |  |
| 5 | -19.954 | 2.143 | 1.53172 / 48.9 | element 3 |
| 6 | -28.533 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 28.533 | 2.143 | 1.53172 / 48.9 | element 4 |
| 9 | 19.954 | d9 | air |  |
| 10 | 29.266 | 5.822 | 1.67003 / 47.3 | element 5 |
| 11 | -64.66 | d11 | air |  |
| 12 | -632.415 | 1.863 | 1.5927 / 35.3 | element 6 |
| 13 | 27.307 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.7 | mm | 0.355 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 88.7 | mm | 0.355 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
