# Reproduction lens, 6 elements, 168.48 mm, f/6

- lens: US4997265A/table-14
- source: US4997265A
- example: Table 14, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 168.48
- f_number: 6
- half_field_deg: 16.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 168.48 mm at f/6,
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
| 1 | 168.48 | 6 | 16.4 | 227.0202 | -2 | 3.942 | 7.622 | 8.909 | 2.655 | 485.2143 |
| 2 | 190.02 | 6.5 | 21.3 | 356.1235 | -1 | 1.018 | 10.546 | 10.546 | 1.018 | 356.1235 |
| 3 | 168.48 | 6 | 16.4 | 485.2143 | -0.5 | 2.655 | 8.909 | 7.622 | 3.942 | 227.0202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.782 | 3.309 | 1.59551 / 39.2 | element 1 |
| 2 | 1897.085 | d2 | air |  |
| 3 | 161.802 | 12.468 | 1.67003 / 47.2 | element 2 |
| 4 | -61.707 | d4 | air |  |
| 5 | -42.215 | 8.001 | 1.78472 / 25.7 | element 3 |
| 6 | -53.865 | 0.503 | air |  |
| 7 | infinity | 0.503 | air | stop |
| 8 | 53.865 | 8.001 | 1.78472 / 25.7 | element 4 |
| 9 | 42.215 | d9 | air |  |
| 10 | 61.707 | 12.468 | 1.67003 / 47.2 | element 5 |
| 11 | -161.802 | d11 | air |  |
| 12 | -1897.085 | 3.309 | 1.59551 / 39.2 | element 6 |
| 13 | 59.782 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 168.48 | mm | 0.674 | printed | lens table of Table 14 in text.md |
| f_2 | focal length | position 2 | 190.02 | mm | 0.76 | printed | lens table of Table 14 in text.md |
| f_3 | focal length | position 3 | 168.48 | mm | 0.674 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
