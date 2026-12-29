# Endoscope objective, 5 elements, 1 mm, f/4.04

- lens: US4986642A/embodiment-3
- source: US4986642A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.04
- half_field_deg: not given
- magnification: -0.1136
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 5 elements with
spherical surfaces only. The focal length is 1 mm at f/4.04. It is used at a magnification of
-0.1136.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.08 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1944 | 1.883 / 40.78 | element 1 |
| 2 | 0.6964 | 0.6552 | air |  |
| 3 | infinity | 0.486 | 1.53172 / 48.9 |  |
| 4 | infinity | 0.319 | air |  |
| 5 | -10.1955 | 0.8448 | 1.68893 / 31.08 | element 2 |
| 6 | -1.1752 | 0.4423 | 1.51633 / 64.15 | element 3 |
| 7 | -1.6858 | 0.2914 | air |  |
| 8 | 9.7282 | 1.2258 | 1.618 / 63.38 | element 4 |
| 9 | -1.022 | 0.1065 | 1.84666 / 23.88 | element 5 |
| 10 | -2.0389 | 0.2078 | air |  |
| 11 | infinity | 0.1215 | 1.51633 / 64.15 | stop |
| 12 | infinity | 4.4957 | 1.8061 / 40.95 |  |
| 13 | infinity | 0.5537702 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -0.789 | mm | 0.00631 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.84 | mm | 0.0147 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  1.85713). The patent means something else, or the number was misread.
- The object distance is printed. The magnification and the last thickness are calculated from it.
