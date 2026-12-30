# Endoscope objective, 6 elements, 24.92 mm, f/5

- lens: US6898022B2/example-2
- source: US6898022B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.92
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Stereo optical system pair for stereo
endoscope system". It has 6 elements with spherical surfaces only. The focal length is 24.92 mm at
f/5.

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
| 1 | infinity | 5.94 | air |  |
| 2 | 23.118 | 2.6 | 1.48749 / 70.23 | element 1 |
| 3 | -55.761 | 3.99 | air |  |
| 4 | -11.096 | 2.3 | 1.80518 / 25.42 | element 2 |
| 5 | -6.486 | 1.3 | 1.60342 / 38.03 | element 3 |
| 6 | 21.275 | 6.05 | air |  |
| 7 | infinity | 3.2 | 1.834 / 37.16 | element 4 |
| 8 | -21.479 | 0.3 | air |  |
| 9 | 19.23 | 4.5 | 1.7725 / 49.6 | element 5 |
| 10 | -13.947 | 1.8 | 1.80518 / 25.42 | element 6 |
| 11 | 44.846 | 22.65 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.92 | mm | 0.0997 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
