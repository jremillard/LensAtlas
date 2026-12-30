# Camera lens, 7 elements, 28.9 mm, f/2.88

- lens: US5528428A/embodiment-11
- source: US5528428A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.9
- f_number: 2.88
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Compact wide-angle objective lens". It has 7
elements with spherical surfaces only. The focal length is 28.9 mm at f/2.88, with a half field of
36.9 degrees. The table gives it focused at infinity and at one near distance, to a magnification of
-0.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d5 | d13 |
|---|---|---|---|
| 1 | infinity | 1.65 | 20.490914 |
| 2 | 252.3 | 1.545 | 24.009914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5065 | 1.5 | 1.53172 / 49.1 | element 1 |
| 2 | 8.7834 | 3.45 | air |  |
| 3 | 12.5521 | 3.95 | 1.84042 / 43.3 | element 2 |
| 4 | -1626.48 | 1 | 1.64831 / 33.8 | element 3 |
| 5 | 12.6942 | d5 | air |  |
| 6 | infinity | 2.35 | air | stop |
| 7 | 45.2763 | 2.5 | 1.80411 / 46.3 | element 4 |
| 8 | -13.7592 | 1 | 1.6727 / 32.2 | element 5 |
| 9 | 56.7133 | 1.15 | air |  |
| 10 | -25.5838 | 2.95 | 1.79668 / 45.4 | element 6 |
| 11 | -10.3313 | 0.8 | air |  |
| 12 | -8.8304 | 1.5 | 1.58144 / 40.8 | element 7 |
| 13 | -16.1578 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.514 | mm | 0.0821 | printed | lens table of Embodiment 11 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 24.0099 | mm | 0.096 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 300 mm. The object distance
  from surface 1 follows from it.
