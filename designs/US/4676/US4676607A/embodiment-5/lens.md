# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4676607A/embodiment-5
- source: US4676607A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Behind stop lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.222 | 10 | 1.76684 / 46.8 | element 1 |
| 2 | 55.31 | 3.333 | air |  |
| 3 | -122.575 | 3.59 | 1.69895 / 30.1 | element 2 |
| 4 | 30.515 | 2.051 | air |  |
| 5 | 53.162 | 10.77 | 1.78797 / 47.5 | element 3 |
| 6 | -37.168 | 2.821 | 1.5168 / 64.1 | element 4 |
| 7 | -180.745 | 79.840112 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 79.2 | mm | 0.634 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -34.6 | mm | 0.277 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 41.7 | mm | 0.334 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 79.834 | mm | 0.319 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  29.3002). The patent means something else, or the number was misread.
