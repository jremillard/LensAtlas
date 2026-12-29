# Reproduction lens, 6 elements, 88.7 mm, f/7.3 to 7.2

- lens: US4997265A/table-1
- source: US4997265A
- example: Table 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 88.7
- f_number: 7.3 to 7.2
- half_field_deg: 17.4
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 88.7 mm at f/7.3 to
7.2, with a half field of 17.4 degrees. It is used at a magnification of -2 to -0.5. The table gives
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
| 1 | 88.7 | 7.3 | 17.4 | 122.8555 | -2 | 1.443 | 2.149 | 0.233 | 0.233 | 2.439 | 1.007 | 258.0847 |
| 2 | 100 | 8 | 19 | 190.4466 | -1 | 0.233 | 2.972 | 0.547 | 0.547 | 2.972 | 0.233 | 190.4466 |
| 3 | 88.7 | 7.2 | 17.4 | 258.0847 | -0.5 | 1.007 | 2.439 | 0.233 | 0.233 | 2.149 | 1.443 | 122.8555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.158 | 1.86 | 1.59551 / 39.2 | element 1 |
| 2 | 4184.603 | d2 | air |  |
| 3 | 77.969 | 5.814 | 1.65844 / 50.9 | element 2 |
| 4 | -25.635 | d4 | air |  |
| 5 | -20.254 | 3.142 | 1.54814 / 45.8 | element 3 |
| 6 | -31.628 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 31.628 | 3.142 | 1.54814 / 45.8 | element 4 |
| 9 | 20.254 | d9 | air |  |
| 10 | 25.635 | 5.814 | 1.65844 / 50.9 | element 5 |
| 11 | -77.969 | d11 | air |  |
| 12 | -4184.603 | 1.86 | 1.59551 / 39.2 | element 6 |
| 13 | 27.158 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.7 | mm | 0.355 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 88.7 | mm | 0.355 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnifications 2, 1, 0.5 without a sign and no object distance. The object
  distances and the last thickness are calculated from them.
