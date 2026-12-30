# Zoom lens, 9 elements, 4.8 to 13 mm, f/5

- lens: US6239920B1/embodiment-3
- source: US6239920B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 4.8 to 13 mm at f/5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 5 | not given | 1.462 | 9.322 | 4.506 | 1 | 7.720944 |
| 2 | 8.9 | 5 | not given | 6.682 | 4.102 | 2.71 | 2.795 | 7.701394 |
| 3 | 13 | 5 | not given | 9.239 | 1.545 | 1.398 | 4.108 | 7.668562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.379 | 0.974 | 1.81263 / 25.46 | element 1 |
| 2 | 18.742 | 1.841 | air |  |
| 3 | 45.699 | 3.285 | 1.62555 / 58.12 | element 2 |
| 4 | -59.599 | 0.2 | air |  |
| 5 | 16.723 | 2.856 | 1.77621 / 49.62 | element 3 |
| 6 | 52.095 | d6 | air |  |
| 7 | 31.91 | 0.689 | 1.8393 / 37.34 | element 4 |
| 8 | 4.831 | 2.341 | air |  |
| 9 | -11.559 | 0.731 | 1.71615 / 53.94 | element 5 |
| 10 | 8.628 | 2.49 | 1.85505 / 23.78 | element 6 |
| 11 | -35.0127 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 31.521 | 2.107 | 1.71615 / 53.94 | element 7 |
| 14 | -37.07 | d14 | air |  |
| 15 | 11.001 | 1.105 | 1.85505 / 23.78 | element 8 |
| 16 | 4.875 | 3.638 | 1.62555 / 58.12 | element 9 |
| 17 | -12.496 | d17 | air |  |
| 18 | infinity | 4.21 | 1.51872 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 13.0871). The
  printed spaces are rounded, and the values change quickly with them.
- Index: the patent says that the index is at the d line, but all 7 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
