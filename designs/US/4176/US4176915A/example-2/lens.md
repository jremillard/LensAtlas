# Camera lens, 7 elements, 100 mm, f/4.5

- lens: US4176915A/example-2
- source: US4176915A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle lens". It has 7 elements with
spherical surfaces only. The focal length is 100 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.105 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.684 | 1.97 | 1.5725 / 57.5 | element 1 |
| 2 | 26.711 | 17.5 | air |  |
| 3 | 35.921 | 26.97 | 1.80218 / 44.4 | element 2 |
| 4 | -32.868 | 0.92 | 1.67163 / 38.8 | element 3 |
| 5 | 45.132 | 3.42 | 1.52 / 70.1 | element 4 |
| 6 | 1644.737 | 4.21 | air |  |
| 7 | -271.053 | 9.21 | 1.60717 / 40.2 | element 5 |
| 8 | -16.487 | 17.37 | 1.71736 / 29.5 | element 6 |
| 9 | -46.184 | 11.05 | air |  |
| 10 | -25.645 | 1.97 | 1.7335 / 51 | element 7 |
| 11 | -43.786 | 69.246239 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 69.238 | mm | 0.277 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third component. The middle of the space
  is taken.
