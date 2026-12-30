# Camera lens, 10 elements, 85 mm, f/1.43

- lens: US5640277A/embodiment-6
- source: US5640277A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large aperture medium telephoto lens system". It
has 10 elements with spherical surfaces only. The focal length is 85 mm at f/1.43. The table gives
it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d17 |
|---|---|---|---|
| 1 | infinity | 17.5995 | 1.0998 |
| 2 | 838.12 | 7.1687 | 11.5306 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.1623 | 3 | 1.7495 / 35.19 | element 1 |
| 2 | 44.5124 | 12 | 1.6935 / 53.75 | element 2 |
| 3 | 303.3092 | 0.2 | air |  |
| 4 | 41.1365 | 6.6 | 1.80411 / 46.55 | element 3 |
| 5 | 62.6437 | 4 | air |  |
| 6 | 117.4447 | 2.4 | 1.71736 / 29.46 | element 4 |
| 7 | 29.0175 | d7 | air |  |
| 8 | 49.1261 | 4.9 | 1.80454 / 39.61 | element 5 |
| 9 | 429.6161 | 2.3 | air |  |
| 10 | -72.2781 | 2.2 | 1.64831 / 33.75 | element 6 |
| 11 | 46.1243 | 4.2 | air |  |
| 12 | infinity | 3.4 | air | stop |
| 13 | -64.7161 | 2 | 1.6727 / 32.17 | element 7 |
| 14 | 53.4446 | 9 | 1.86994 / 39.82 | element 8 |
| 15 | -58.3755 | 0.2 | air |  |
| 16 | 105.647 | 3.4 | 1.80411 / 46.55 | element 9 |
| 17 | -269.3714 | d17 | air |  |
| 18 | -263.6411 | 1.8 | 1.77279 / 49.45 | element 10 |
| 19 | -217.5969 | 38.1198 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.12 | mm | 0.152 | printed | lens table of Embodiment 6 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 7, 17 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
