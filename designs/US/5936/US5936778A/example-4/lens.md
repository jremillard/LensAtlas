# Endoscope objective, 5 elements, 1 mm

- lens: US5936778A/example-4
- source: US5936778A
- example: Example 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 58.65
- magnification: -0.1094
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 58.65 degrees. It is used at a magnification of -0.1094.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.4581 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 58.65 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4229 | 1.83481 / 42.7 | element 1 |
| 2 | 0.8458 | 0.3524 | air |  |
| 3 | 2.8194 | 0.4229 | 1.71301 / 53.9 | element 2 |
| 4 | 1.1279 | 0.7616 | air |  |
| 5 | infinity | 0.0564 | air | stop |
| 6 | 11.2775 | 1.2969 | 1.62041 / 60.3 | element 3 |
| 7 | -1.3546 | 0.141 | air |  |
| 8 | 13.1483 | 1.2687 | 1.62041 / 60.3 | element 4 |
| 9 | -1.1278 | 0.4934 | 1.84666 / 23.8 | element 5 |
| 10 | -2.6153 | 0.5 | air |  |
| 11 | infinity | 4.8749 | 1.5592 / 53.9 |  |
| 12 | infinity | 0.00003123188 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.517 | mm | 0.0141 | printed | lens table of Example 4 in text.md |
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
