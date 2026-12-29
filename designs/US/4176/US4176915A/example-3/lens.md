# Camera lens, 7 elements, 100 mm, f/4

- lens: US4176915A/example-3
- source: US4176915A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle lens". It has 7 elements with
spherical surfaces only. The focal length is 100 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.35 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.091 | 2.42 | 1.56883 / 56 | element 1 |
| 2 | 28.333 | 19.09 | air |  |
| 3 | 37.348 | 28.03 | 1.80218 / 44.4 | element 2 |
| 4 | -35.515 | 1.06 | 1.67163 / 38.8 | element 3 |
| 5 | 45.455 | 3.79 | 1.52 / 70.1 | element 4 |
| 6 | 939.394 | 4.7 | air |  |
| 7 | -351.515 | 7.58 | 1.56732 / 42.8 | element 5 |
| 8 | -18.121 | 18.33 | 1.69895 / 30 | element 6 |
| 9 | -46.061 | 10.53 | air |  |
| 10 | -25.348 | 2.27 | 1.58267 / 46.5 | element 7 |
| 11 | -46.874 | 70.193142 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 70.197 | mm | 0.281 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third component. The middle of the space
  is taken.
