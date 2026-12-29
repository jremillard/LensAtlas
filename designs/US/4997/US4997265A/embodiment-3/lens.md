# Reproduction lens, 6 elements, 88.7 mm, f/7.4 to 7.3

- lens: US4997265A/embodiment-3
- source: US4997265A
- example: Embodiment 3, in text.md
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
| 1 | 88.7 | 7.4 | 17.4 | 122.444 | -2 | 1.626 | 1.932 | 0.233 | 0.233 | 2.262 | 1.071 | 258.0896 |
| 2 | 100 | 8 | 19 | 190.2516 | -1 | 0.233 | 2.73 | 0.716 | 0.716 | 2.73 | 0.233 | 190.251 |
| 3 | 88.7 | 7.3 | 17.4 | 258.0898 | -0.5 | 1.071 | 2.262 | 0.233 | 0.233 | 1.932 | 1.626 | 122.4438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.152 | 1.861 | 1.72342 / 38 | element 1 |
| 2 | -180.948 | d2 | air |  |
| 3 | 109.244 | 5.107 | 1.7432 / 49.3 | element 2 |
| 4 | -27.385 | d4 | air |  |
| 5 | -21.825 | 4.472 | 1.56732 / 42.8 | element 3 |
| 6 | -37.428 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 37.438 | 4.472 | 1.56732 / 42.8 | element 4 |
| 9 | 21.825 | d9 | air |  |
| 10 | 27.385 | 5.107 | 1.7432 / 49.3 | element 5 |
| 11 | -109.244 | d11 | air |  |
| 12 | 180.948 | 1.861 | 1.72342 / 38 | element 6 |
| 13 | 29.152 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.7 | mm | 0.355 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 88.7 | mm | 0.355 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
