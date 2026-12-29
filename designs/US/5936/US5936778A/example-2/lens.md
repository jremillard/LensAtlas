# Endoscope objective, 5 elements, 1 mm

- lens: US5936778A/example-2
- source: US5936778A
- example: Example 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 60.25
- magnification: -0.1112
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 60.25 degrees. It is used at a magnification of -0.1112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.3138 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.25 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.4079 | 0.4157 | 1.883 / 41 | element 1 |
| 2 | 0.9677 | 0.1906 | air |  |
| 3 | 2.1408 | 0.4157 | 1.62041 / 60.3 | element 2 |
| 4 | 1.015 | 0.9508 | air |  |
| 5 | infinity | 0.0554 | air | stop |
| 6 | infinity | 1.2747 | 1.62041 / 60.3 | element 3 |
| 7 | -1.3315 | 0.1386 | air |  |
| 8 | 12.924 | 1.2471 | 1.62041 / 60.3 | element 4 |
| 9 | -1.078 | 0.485 | 1.84666 / 23.8 | element 5 |
| 10 | -2.5707 | 1.1107 | air |  |
| 11 | infinity | 3.8586 | 1.5592 / 53.9 |  |
| 12 | infinity | -0.00607528 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.468 | mm | 0.0139 | printed | lens table of Example 2 in text.md |
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
