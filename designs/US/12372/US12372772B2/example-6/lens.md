# Endoscope objective, 6 elements, 0.887 mm, f/8.25

- lens: US12372772B2/example-6
- source: US12372772B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.887
- f_number: 8.25
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective optical system for
endoscope and endoscope". It has 6 elements with spherical surfaces only. The focal length is 0.887
mm at f/8.25, with a half field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88299 / 40.78 | element 1 |
| 2 | 1.2089 | 0.4943 | air |  |
| 3 | infinity | 0.35 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.035 | air |  |
| 5 | infinity | 0.3497 | 1.95375 / 32.32 | element 2 |
| 6 | 1.2884 | 1.5093 | 1.7888 / 28.43 | element 3 |
| 7 | -2.1035 | 0.8958 | air |  |
| 8 | infinity | 0.0765 | air | stop |
| 9 | -2.058 | 0.4244 | 1.497 / 81.54 | element 4 |
| 10 | -1.1806 | 0.1 | air |  |
| 11 | 13.3819 | 0.6375 | 1.497 / 81.54 | element 5 |
| 12 | -0.705 | 0.3 | 2.00069 / 25.46 | element 6 |
| 13 | -1.1319 | 0.3959 | air |  |
| 14 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 15 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 16 | infinity | 0.4 | 1.47144 / 65.41 |  |
| 17 | infinity | 0.0111 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.887 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.221 | mm | 0.00888 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
