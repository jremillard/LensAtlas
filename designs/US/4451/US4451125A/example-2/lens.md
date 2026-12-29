# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US4451125A/example-2
- source: US4451125A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 32.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Behind aperture lens system".
It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half
field of 32.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.207 | 8.587 | 1.804 / 46.6 | element 1 |
| 2 | 53.09 | 2.458 | air |  |
| 3 | 234.799 | 2.369 | 1.68893 / 31.1 | element 2 |
| 4 | 26.946 | 1.184 | air |  |
| 5 | 34.127 | 5.774 | 1.7859 / 44.2 | element 3 |
| 6 | 161.476 | 1.954 | air |  |
| 7 | -85.964 | 2.221 | 1.64769 / 33.8 | element 4 |
| 8 | 42.936 | 0.888 | air |  |
| 9 | 64.481 | 8.587 | 1.834 / 37.2 | element 5 |
| 10 | -78.055 | 76.727905 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
