# Reproduction lens, 6 elements, 88.7 mm, f/7.4

- lens: US4997265A/embodiment-3
- source: US4997265A
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.7
- f_number: 7.4
- half_field_deg: 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Zoom lens for variable power copying
apparatus". It has 6 elements with spherical surfaces only. The focal length is 88.7 mm at f/7.4,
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
| 1 | -29.152 | 1.861 | 1.72342 / 38 | element 1 |
| 2 | -180.948 | 1.626 | air |  |
| 3 | 109.244 | 5.107 | 1.7432 / 49.3 | element 2 |
| 4 | -27.385 | 1.932 | air |  |
| 5 | -21.825 | 4.472 | 1.56732 / 42.8 | element 3 |
| 6 | -37.428 | 0.233 | air |  |
| 7 | infinity | 0.233 | air | stop |
| 8 | 37.438 | 4.472 | 1.56732 / 42.8 | element 4 |
| 9 | 21.825 | 2.262 | air |  |
| 10 | 27.385 | 5.107 | 1.7432 / 49.3 | element 5 |
| 11 | -109.244 | 1.071 | air |  |
| 12 | 180.948 | 1.861 | 1.72342 / 38 | element 6 |
| 13 | 29.152 | 80.705396 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.7 | mm | 0.355 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 17.4 deg | 34.5 | mm | 0.69 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 27.5967). The
  patent means something else, or the number was misread.
- The space after surface 2, 4, 6, 7, 9, 11 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
