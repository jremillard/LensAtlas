# Reproduction lens, 6 elements, 88.7 mm, f/7.4

- lens: US4997265A/embodiment-2
- source: US4997265A
- example: Embodiment 2, in text.md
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
| 1 | -27.307 | 1.863 | 1.5927 / 35.3 | element 1 |
| 2 | 632.415 | 1.42 | air |  |
| 3 | 64.66 | 5.822 | 1.67003 / 47.3 | element 2 |
| 4 | -29.266 | 4.116 | air |  |
| 5 | -19.954 | 2.143 | 1.53172 / 48.9 | element 3 |
| 6 | -28.533 | 0.185 | air |  |
| 7 | infinity | 0.358 | air | stop |
| 8 | 28.533 | 2.143 | 1.53172 / 48.9 | element 4 |
| 9 | 19.954 | 4.527 | air |  |
| 10 | 29.266 | 5.822 | 1.67003 / 47.3 | element 5 |
| 11 | -64.66 | 0.964 | air |  |
| 12 | -632.415 | 1.863 | 1.5927 / 35.3 | element 6 |
| 13 | 27.307 | 79.207699 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.7 | mm | 0.355 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 17.4 deg | 34.5 | mm | 0.69 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 27.6044). The
  patent means something else, or the number was misread.
- The space after surface 2, 4, 6, 7, 9, 11 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
