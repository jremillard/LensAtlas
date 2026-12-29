# Telephoto lens, 6 elements, 135 mm, f/1.8

- lens: US4812027A/embodiment-3
- source: US4812027A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 1.8
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Gauss type near focus lens". It has 6
elements with spherical surfaces only. The focal length is 135 mm at f/1.8, with a half field of 9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.175 | 12.5 | 1.72 / 50.28 | element 1 |
| 2 | 672.339 | 0.2 | air |  |
| 3 | 52.487 | 8.5 | 1.6935 / 53.76 | element 2 |
| 4 | 124.028 | 2.6 | air |  |
| 5 | 292.492 | 9.451 | 1.71736 / 29.48 | element 3 |
| 6 | 32.828 | 43 | air |  |
| 7 | -43.586 | 2.5 | 1.61293 / 36.99 | element 4 |
| 8 | 188.553 | 9.791 | air |  |
| 9 | 525.022 | 6.2 | 1.6935 / 53.76 | element 5 |
| 10 | -55.564 | 0.2 | air |  |
| 11 | 112.917 | 5 | 1.6935 / 53.76 | element 6 |
| 12 | -614.486 | 58.25065 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 32.5126 | mm | 0.13 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 58.2507). The
  patent means something else, or the number was misread.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
