# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US4451125A/example-3
- source: US4451125A
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Behind aperture lens system".
It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half
field of 31.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.626 | 8.707 | 1.883 / 40.8 | element 1 |
| 2 | 52.561 | 2.023 | air |  |
| 3 | 145.047 | 2.345 | 1.78472 / 25.7 | element 2 |
| 4 | 26.384 | 1.349 | air |  |
| 5 | 36.182 | 5.013 | 1.804 / 46.6 | element 3 |
| 6 | 145.047 | 2.052 | air |  |
| 7 | -75.987 | 2.257 | 1.58913 / 61 | element 4 |
| 8 | 41.77 | 0.792 | air |  |
| 9 | 58.398 | 9.147 | 1.757 / 47.9 | element 5 |
| 10 | -69.948 | 76.088412 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
