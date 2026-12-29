# Camera lens, 7 elements, 22.1 mm, f/7.4

- lens: US5001510A/embodiment-5
- source: US5001510A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.1
- f_number: 7.4
- half_field_deg: 27.1
- magnification: -0.1231
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 7
elements with spherical surfaces only. The focal length is 22.1 mm at f/7.4, with a half field of
27.1 degrees. It is used at a magnification of -0.1231.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 182.6 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.1 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5702 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.8842 | air |  |
| 3 | 46.2712 | 1.0112 | 1.56883 / 56.34 | element 1 |
| 4 | 9.7664 | 6.9715 | air |  |
| 5 | 28.7363 | 3.9191 | 1.6968 / 55.52 | element 2 |
| 6 | 84.2432 | 0.0628 | air |  |
| 7 | 19.4234 | 1.3692 | 1.61293 / 37 | element 3 |
| 8 | 48.0304 | 0.0816 | air |  |
| 9 | 14.9202 | 4.5346 | 1.62041 / 60.27 | element 4 |
| 10 | -28.4261 | 0.2889 | air |  |
| 11 | infinity | 1.3189 | air | stop |
| 12 | -18.4085 | 0.5339 | 1.66446 / 35.71 | element 5 |
| 13 | 9.7287 | 1.0049 | air |  |
| 14 | 99.3142 | 0.5339 | 1.58267 / 46.33 | element 6 |
| 15 | 7.7252 | 3.2031 | 1.6516 / 58.67 | element 7 |
| 16 | -12.5801 | 26.5812 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.1 | mm | 0.0884 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed (l1). The magnification and the last thickness are calculated from
  it.
