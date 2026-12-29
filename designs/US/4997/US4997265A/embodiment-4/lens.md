# Reproduction lens, 6 elements, 88.8 mm, f/7.3

- lens: US4997265A/embodiment-4
- source: US4997265A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.8
- f_number: 7.3
- half_field_deg: 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 88.8 mm at f/7.3,
with a half field of 17.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.199 | 3.57 | 1.834 / 37.3 | element 1 |
| 2 | -66.222 | 1.434 | air |  |
| 3 | -3061.571 | 5.122 | 1.7432 / 49.3 | element 2 |
| 4 | -22.497 | 0.472 | air |  |
| 5 | -20.82 | 1.86 | 1.56732 / 42.8 | element 3 |
| 6 | -41.251 | 2.029 | air |  |
| 7 | infinity | 2.054 | air | stop |
| 8 | 41.241 | 1.86 | 1.56732 / 42.8 | element 4 |
| 9 | 20.82 | 0.55 | air |  |
| 10 | 22.497 | 5.122 | 1.7432 / 49.3 | element 5 |
| 11 | 3061.571 | 1.715 | air |  |
| 12 | 66.222 | 3.57 | 1.834 / 37.3 | element 6 |
| 13 | 27.199 | 79.909567 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.8 | mm | 0.355 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 17.4 deg | 34.5 | mm | 0.69 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 27.7065). The
  patent means something else, or the number was misread.
- The space after surface 2, 4, 6, 7, 9, 11 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
