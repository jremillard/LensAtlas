# Telephoto lens, 6 elements, 9.545 mm, f/4

- lens: US7808725B2/example-1
- source: US7808725B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.545
- f_number: 4
- half_field_deg: 9.7
- magnification: -0.009546
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Medical Systems Corp. from the patent "Taking optical system". It has 6
elements with spherical surfaces only. The focal length is 9.545 mm at f/4, with a half field of 9.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 14. The patent calls it a flare stop. It is the only one.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.8 | 1.883 / 40.76 |  |
| 2 | infinity | 1.2 | air |  |
| 3 | infinity | 3 | 1.8061 / 40.92 |  |
| 4 | infinity | 3 | 1.8061 / 40.92 |  |
| 5 | infinity | 0.6 | air |  |
| 6 | infinity | 3.2 | 1.8061 / 40.92 |  |
| 7 | infinity | 5 | 1.8061 / 40.92 |  |
| 8 | infinity | 1.68 | air |  |
| 9 | 9.535 | 2.3 | 1.72916 / 54.68 | element 1 |
| 10 | -16.869 | 1 | 1.84666 / 23.78 | element 2 |
| 11 | infinity | 0.15 | air |  |
| 12 | 10.546 | 1.6 | 1.883 / 40.76 | element 3 |
| 13 | 18.46 | 0.2 | air |  |
| 14 | infinity | 0.03 | air | stop |
| 15 | infinity | 1 | 1.494 / 75 |  |
| 16 | infinity | 0.15 | air |  |
| 17 | 24.242 | 2.5 | 1.7725 / 49.6 | element 4 |
| 18 | -8.754 | 1 | 1.84666 / 23.78 | element 5 |
| 19 | infinity | 1.78 | air |  |
| 20 | -4.554 | 1.4 | 1.51633 / 64.14 | element 6 |
| 21 | infinity | 0.03 | 1.51 / 64.1 |  |
| 22 | infinity | 1 | 1.61062 / 50.5 |  |
| 23 | infinity | 0.01 | 1.52 / 64.1 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.545 | mm | 0.0382 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed back focus of 0.65 mm is the length in air of everything behind the last lens: 0.03 /
  1.51 + 1 / 1.61062 + 0.01 / 1.52 = 0.647 mm.
- The lens is focused by moving the first group. The table has the setting for an object at 1000 mm.
  For an object at 166 mm the space after surface 8 is 1.36358 and after surface 19 is 2.09642, for
  light that converges to a point 500 mm behind surface 1 (printed as -500) 1.88201 and 1.57799.
