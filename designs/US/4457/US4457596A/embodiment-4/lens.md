# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4457596A/embodiment-4
- source: US4457596A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Behind diaphragm lens". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.342 | 5.7141 | 1.7335 / 51.1 | element 1 |
| 2 | 54.496 | 0.2857 | air |  |
| 3 | 39.985 | 5.1427 | 1.7481 / 52.1 | element 2 |
| 4 | 70.504 | 2.9485 | air |  |
| 5 | -364.848 | 2.5714 | 1.68893 / 31.1 | element 3 |
| 6 | 28.116 | 4.9799 | air |  |
| 7 | 84.144 | 8.5712 | 1.72 / 50.3 | element 4 |
| 8 | -34.065 | 2.2857 | 1.56384 / 60.8 | element 5 |
| 9 | -182.001 | 74.863124 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 105.1 | mm | 0.841 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 115.2 | mm | 0.922 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -37.8 | mm | 0.302 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 74.9 | mm | 0.3 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the last lens. Its distance is not printed.
