# Reproduction lens, 6 elements, 169.94 mm, f/6

- lens: US4997265A/embodiment-8
- source: US4997265A
- example: Embodiment 8, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 169.94
- f_number: 6
- half_field_deg: 16.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 169.94 mm at f/6,
with a half field of 16.4 degrees. It is used at a magnification of -2 to -0.5. The table gives 3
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
| 1 | 169.94 | 6 | 16.4 | 230.2635 | -2 | 3.1 | 8.569 | 9.819 | 1.85 | 490.7429 |
| 2 | 190 | 6.5 | 21.3 | 357.2931 | -1 | 0.5 | 11.17 | 11.17 | 0.5 | 357.3361 |
| 3 | 169.94 | 6 | 16.4 | 490.7096 | -0.5 | 1.85 | 9.819 | 8.569 | 3.1 | 230.2981 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.952 | 3.225 | 1.72342 / 38 | element 1 |
| 2 | -439.204 | d2 | air |  |
| 3 | 260.95 | 11.534 | 1.743 / 49.2 | element 2 |
| 4 | -62.276 | d4 | air |  |
| 5 | -42.449 | 8.072 | 1.71736 / 29.5 | element 3 |
| 6 | -53.387 | 0.5 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 53.387 | 8.072 | 1.71736 / 29.5 | element 4 |
| 9 | 42.449 | d9 | air |  |
| 10 | 62.276 | 11.534 | 1.7433 / 49.2 | element 5 |
| 11 | -260.95 | d11 | air |  |
| 12 | 439.204 | 3.225 | 1.72342 / 38 | element 6 |
| 13 | 58.952 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 169.94 | mm | 0.68 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 190 | mm | 0.76 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 169.94 | mm | 0.68 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
