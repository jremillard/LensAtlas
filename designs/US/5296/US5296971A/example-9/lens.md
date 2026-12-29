# Endoscope objective, 4 elements, 1 mm, f/3.63

- lens: US5296971A/example-9
- source: US5296971A
- example: Example 9, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.63
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/3.63,
with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.329 | 1.883 / 40.78 | element 1 |
| 2 | 0.5795 | 0.3629 | air |  |
| 3 | 2.8246 | 1.0822 | 1.72915 / 54.68 | element 2 |
| 4 | -1.059 | 0.0866 | air |  |
| 5 | infinity | 0.3463 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.026 | air |  |
| 7 | infinity | 0.5368 | 1.52 / 74 |  |
| 8 | infinity | 0.8715 | air |  |
| 9 | 2.8312 | 0.8225 | 1.6968 / 55.52 | element 3 |
| 10 | -1.0375 | 0.2071 | 1.84666 / 23.78 | element 4 |
| 11 | -2.6812 | 0.0866 | air |  |
| 12 | infinity | 0.3463 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.3154 | air |  |
| 14 | infinity | 0.8658 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.087798 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
