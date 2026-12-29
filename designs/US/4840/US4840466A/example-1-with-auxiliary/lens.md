# Camera lens, 7 elements, 200 mm, f/5.6

- lens: US4840466A/example-1-with-auxiliary
- source: US4840466A
- example: Numerical Example 1 with auxiliary unit, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 5.6
- half_field_deg: 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Changeable magnification optical system".
It has 7 elements with spherical surfaces only. The focal length is 200 mm at f/5.6, with a half
field of 14.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.715 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.3 | 11.25 | 1.7725 / 49.6 | element 1 |
| 2 | 103.04 | 2.61 | air |  |
| 3 | -167.04 | 4.25 | 1.72151 / 29.2 | element 2 |
| 4 | 30.74 | 3.57 | air |  |
| 5 | 298.96 | 1.86 | 1.58144 / 40.7 | element 3 |
| 6 | 34.29 | 9 | 1.8061 / 40.9 | element 4 |
| 7 | -78.09 | 3.57 | air |  |
| 8 | infinity | 5.36 | air | stop |
| 9 | -334.71 | 5.93 | 1.69895 / 30.1 | element 5 |
| 10 | -35.65 | 2.64 | air |  |
| 11 | -31.08 | 2.18 | 1.883 / 40.8 | element 6 |
| 12 | 92.89 | 0.29 | air |  |
| 13 | 57.71 | 7.46 | 1.53256 / 45.9 | element 7 |
| 14 | -349.81 | 117.36118 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Numerical Example 1 with auxiliary unit in text.md |
| bf | paraxial focus from the last surface of the table |  | 117.5 | mm | 0.47 | printed | lens table of Numerical Example 1 with auxiliary unit in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- This is the master unit of Numerical Example 1 with its auxiliary unit behind it.
