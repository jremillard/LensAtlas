# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4676607A/embodiment-2
- source: US4676607A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Behind stop lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.481 | 10.858 | 1.77261 / 49.4 | element 1 |
| 2 | 72.782 | 2.857 | air |  |
| 3 | -176.257 | 4.857 | 1.71728 / 29.5 | element 2 |
| 4 | 30.292 | 2.572 | air |  |
| 5 | 60.131 | 10.572 | 1.79654 / 45.5 | element 3 |
| 6 | -38.204 | 2.572 | 1.51709 / 64.2 | element 4 |
| 7 | -494.155 | 76.183795 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 67.9 | mm | 0.543 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -35.7 | mm | 0.286 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 47.8 | mm | 0.382 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 76.183 | mm | 0.305 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  30.7966). The patent means something else, or the number was misread.
