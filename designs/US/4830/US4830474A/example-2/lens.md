# Zoom lens, 6 elements, 36 mm, f/3.5

- lens: US4830474A/example-2
- source: US4830474A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.5
- half_field_deg: 30.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 6 elements with spherical surfaces only. The focal length is 36 mm at f/3.5, with a half field
of 30.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.975 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.03 | 3.58 | 1.7725 / 49.6 | element 1 |
| 2 | -101.27 | 0.75 | air |  |
| 3 | -33.67 | 1.38 | 1.62588 / 35.7 | element 2 |
| 4 | 22.89 | 2.22 | air |  |
| 5 | -27.6 | 2.77 | 1.81554 / 44.3 | element 3 |
| 6 | -19.46 | 1.77 | air |  |
| 7 | infinity | 2.39 | air | stop |
| 8 | 23.91 | 2.05 | 1.834 / 37.2 | element 4 |
| 9 | -73.17 | 1.08 | air |  |
| 10 | -21.6 | 1.39 | 1.69895 / 30.1 | element 5 |
| 11 | 28.12 | 1.33 | air |  |
| 12 | -26.66 | 2.81 | 1.7725 / 49.6 | element 6 |
| 13 | -14.46 | 27.082395 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 1 is printed as 20.03 and taken as 23.03. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
