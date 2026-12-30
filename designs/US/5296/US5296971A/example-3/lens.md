# Endoscope objective, 4 elements, 1 mm, f/3.63

- lens: US5296971A/example-3
- source: US5296971A
- example: Example 3, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.63
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/3.63,
with a half field of 66.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3595 | 1.883 / 40.78 | element 1 |
| 2 | 0.7364 | 0.6403 | air |  |
| 3 | 2.7059 | 1.4187 | 1.72916 / 54.68 | element 2 |
| 4 | -1.5155 | 0.0946 | air |  |
| 5 | infinity | 0.3784 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0284 | air |  |
| 7 | infinity | 0.5866 | 1.52 / 74 |  |
| 8 | infinity | 0.0946 | air |  |
| 9 | 2.2462 | 0.9942 | 1.6968 / 55.52 | element 3 |
| 10 | -0.9387 | 0.249 | 1.84666 / 23.78 | element 4 |
| 11 | -5.832 | 0.0946 | air |  |
| 12 | infinity | 0.3784 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.406 | air |  |
| 14 | infinity | 0.9461 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.081073 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 4 is printed as 1.5155 and taken as -1.5155. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
