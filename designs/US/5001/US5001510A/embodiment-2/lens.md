# Camera lens, 6 elements, 27.9 mm, f/5.6

- lens: US5001510A/embodiment-2
- source: US5001510A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.9
- f_number: 5.6
- half_field_deg: 22.3
- magnification: -0.122
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 6
elements with spherical surfaces only. The focal length is 27.9 mm at f/5.6, with a half field of
22.3 degrees. It is used at a magnification of -0.122.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 199.9 from surface 1.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.3 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.2721 | 1.51633 / 64.15 |  |
| 2 | infinity | 3.2856 | air |  |
| 3 | 57.2253 | 5.223 | 1.713 / 53.84 | element 1 |
| 4 | -446.6081 | 5.1008 | air |  |
| 5 | 130.8937 | 2.9908 | 1.6968 / 55.52 | element 2 |
| 6 | 13.4813 | 21.0146 | air |  |
| 7 | 74.6434 | 16.9643 | 1.79952 / 42.24 | element 3 |
| 8 | -34.0508 | 1.2924 | air |  |
| 9 | infinity | 6.212 | air | stop |
| 10 | -19.7696 | 2.0125 | 1.78472 / 25.71 | element 4 |
| 11 | 42.5642 | 1.9256 | air |  |
| 12 | 336.0194 | 2.9341 | 1.62299 / 58.14 | element 5 |
| 13 | -25.2033 | 0.3546 | air |  |
| 14 | 109.0885 | 3.8116 | 1.6223 / 53.2 | element 6 |
| 15 | -24.7665 | 46.53812 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.9 | mm | 0.112 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed (l1). The magnification and the last thickness are calculated from
  it.
