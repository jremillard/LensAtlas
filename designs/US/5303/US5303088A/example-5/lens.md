# Camera lens, 7 elements, 92.83 mm, f/4.5

- lens: US5303088A/example-5
- source: US5303088A
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 92.83
- f_number: 4.5
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
with spherical surfaces only. The focal length is 92.83 mm at f/4.5, with a half field of 27.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.525 | 6.67 | 1.68893 / 31.1 | element 1 |
| 2 | 274.798 | 0.2 | air |  |
| 3 | 87.114 | 3 | 1.51633 / 64.2 | element 2 |
| 4 | 28.232 | 17.64 | air |  |
| 5 | 78.913 | 2.5 | 1.6968 / 55.5 | element 3 |
| 6 | 36.969 | 31.22 | air |  |
| 7 | 51.694 | 7 | 1.51742 / 52.4 | element 4, stop |
| 8 | 89.91 | 21.21 | air |  |
| 9 | -88.376 | 2 | 1.834 / 37.2 | element 5 |
| 10 | 79.869 | 11.64 | 1.51633 / 64.2 | element 6 |
| 11 | -46.578 | 0.2 | air |  |
| 12 | 174.548 | 9.92 | 1.51633 / 64.2 | element 7 |
| 13 | -68.838 | 183.980245 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 92.83 | mm | 0.371 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
