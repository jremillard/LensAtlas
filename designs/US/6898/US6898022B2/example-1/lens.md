# Endoscope objective, 5 elements, 22 mm, f/5.5

- lens: US6898022B2/example-1
- source: US6898022B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- f_number: 5.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Stereo optical system pair for stereo
endoscope system". It has 5 elements with spherical surfaces only. The focal length is 22 mm at
f/5.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.26 | air |  |
| 2 | -13.703 | 3.24 | 1.48749 / 70.23 | element 1 |
| 3 | 13.703 | 2.5 | 1.8061 / 40.92 | element 2 |
| 4 | 25.201 | 3.45 | air |  |
| 5 | infinity | 3 | 1.7725 / 49.6 | element 3 |
| 6 | -21.275 | 0.2 | air |  |
| 7 | 24.055 | 4.94 | 1.72916 / 54.68 | element 4 |
| 8 | -14.353 | 1.7 | 1.84666 / 23.78 | element 5 |
| 9 | -79.774 | 25.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22 | mm | 0.088 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
