# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4161350A/example-1
- source: US4161350A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telescopic photographing lens
system". It has 4 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a
half field of 6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.692 | 4.026 | 1.51633 / 64.1 | element 1 |
| 2 | -111.38 | 2.226 | air |  |
| 3 | -74.103 | 1.282 | 1.68893 / 31.1 | element 2 |
| 4 | 102.736 | 10.031 | air |  |
| 5 | 41.067 | 3.569 | 1.6223 / 53.2 | element 3 |
| 6 | -2355.821 | 43.231 | air |  |
| 7 | -17.489 | 2.308 | 1.51633 / 64.1 | element 4 |
| 8 | -34.694 | 27.683246 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 27.68 | mm | 0.111 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is the angle of view of about ±6 degrees that the text names for the invention as a
  whole.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
