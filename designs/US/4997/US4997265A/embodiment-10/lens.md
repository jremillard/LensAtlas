# Reproduction lens, 6 elements, 169 mm, f/6

- lens: US4997265A/embodiment-10
- source: US4997265A
- example: Embodiment 10, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 169
- f_number: 6
- half_field_deg: 16.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 169 mm at f/6, with
a half field of 16.4 degrees. It is used at a magnification of -2 to -0.5. The table gives 3
positions.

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
| 1 | 169 | 6 | 16.4 | 226.5556 | -2 | 3.886 | 9.475 | 10.704 | 2.657 | 485.1816 |
| 2 | 190 | 6.5 | 21.3 | 354.2441 | -1 | 0.5 | 12.861 | 12.861 | 0.5 | 354.2441 |
| 3 | 169 | 6 | 16.4 | 485.1816 | -0.5 | 2.657 | 10.704 | 9.475 | 3.886 | 226.5556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.832 | 3 | 1.53172 / 48.8 | element 1 |
| 2 | 1805.172 | d2 | air |  |
| 3 | 152.751 | 10.23 | 1.713 / 53.9 | element 2 |
| 4 | -72.12 | d4 | air |  |
| 5 | -47.409 | 7.909 | 1.7552 / 27.5 | element 3 |
| 6 | -63.844 | 0.5 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 63.844 | 7.909 | 1.7552 / 27.5 | element 4 |
| 9 | 47.409 | d9 | air |  |
| 10 | 72.12 | 10.23 | 1.713 / 53.9 | element 5 |
| 11 | -152.751 | d11 | air |  |
| 12 | -1805.172 | 3 | 1.53172 / 48.8 | element 6 |
| 13 | 60.832 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 169 | mm | 0.676 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 190 | mm | 0.76 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 169 | mm | 0.676 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
