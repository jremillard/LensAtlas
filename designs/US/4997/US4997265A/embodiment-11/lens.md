# Reproduction lens, 6 elements, 169.15 mm, f/6

- lens: US4997265A/embodiment-11
- source: US4997265A
- example: Embodiment 11, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 169.15
- f_number: 6
- half_field_deg: 16.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 169.15 mm at f/6,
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
| 1 | 169.15 | 6 | 16.4 | 227.5562 | -2 | 3.98 | 8.57 | 9.774 | 2.777 | 486.2743 |
| 2 | 190.18 | 6.5 | 21.3 | 355.3066 | -1 | 0.5 | 12.05 | 12.05 | 0.5 | 355.3066 |
| 3 | 169.15 | 6 | 16.4 | 486.2743 | -0.5 | 2.777 | 9.774 | 8.57 | 3.98 | 227.5562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.853 | 3 | 1.56732 / 42.8 | element 1 |
| 2 | -6774.222 | d2 | air |  |
| 3 | 173.988 | 9.12 | 1.7433 / 49.2 | element 2 |
| 4 | -74.2 | d4 | air |  |
| 5 | -49.126 | 10.03 | 1.78472 / 25.7 | element 3 |
| 6 | -66.698 | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 66.698 | 10.03 | 1.78472 / 25.7 | element 4 |
| 9 | 49.126 | d9 | air |  |
| 10 | 74.2 | 9.12 | 1.7433 / 49.2 | element 5 |
| 11 | -173.988 | d11 | air |  |
| 12 | 6774.222 | 3 | 1.56732 / 42.8 | element 6 |
| 13 | 63.853 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 169.15 | mm | 0.677 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 190.18 | mm | 0.761 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 169.15 | mm | 0.677 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
