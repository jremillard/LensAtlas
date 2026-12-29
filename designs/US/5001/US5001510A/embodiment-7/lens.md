# Camera lens, 6 elements, 36.759 mm

- lens: US5001510A/embodiment-7
- source: US5001510A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 36.759
- f_number: not given
- half_field_deg: 25.01
- magnification: -0.123
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 6
elements with spherical surfaces only. The focal length is 36.759 mm, with a half field of 25.01
degrees. It is used at a magnification of -0.123.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 295 from surface 1.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.01 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.859 | 3.3316 | 1.72 / 43.7 | element 1 |
| 2 | -153.8113 | 0.15 | air |  |
| 3 | 31.4745 | 2.47 | 1.62041 / 60.27 | element 2 |
| 4 | 15.2028 | 20.9973 | air |  |
| 5 | 35.6602 | 10.7681 | 1.8044 / 39.62 | element 3 |
| 6 | -65.5498 | 0.3279 | air |  |
| 7 | infinity | 2.4901 | air | stop |
| 8 | -24.0271 | 1.96 | 1.78472 / 25.71 | element 4 |
| 9 | 43.5331 | 2.05 | air |  |
| 10 | -32.0967 | 2.94 | 1.62041 / 60.27 | element 5 |
| 11 | -17.7915 | 0.6 | air |  |
| 12 | 281.1523 | 3.46 | 1.61272 / 58.75 | element 6 |
| 13 | -25.2132 | 48.28154 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.759 | mm | 0.147 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object distance is printed (l1). The magnification and the last thickness are calculated from
  it.
