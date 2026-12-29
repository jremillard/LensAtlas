# Camera lens, 10 elements, 98.7 mm, f/8

- lens: US4709997A/embodiment-3
- source: US4709997A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 98.7
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 98.7 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.161 | 2.63 | 1.71736 / 29.5 | element 1 |
| 2 | 81.871 | 12.74 | 1.49782 / 82.3 | element 2 |
| 3 | -438.104 | 0.1 | air |  |
| 4 | 72.32 | 7 | 1.49782 / 82.3 | element 3 |
| 5 | 171.932 | 2.56 | air |  |
| 6 | 608.486 | 1.41 | 1.59319 / 67.9 | element 4 |
| 7 | 26.822 | 7.05 | air |  |
| 8 | -1192.859 | 4.53 | 1.71736 / 29.5 | element 5 |
| 9 | -98.582 | 1.61 | 1.59319 / 67.9 | element 6 |
| 10 | 51.421 | 2.01 | air |  |
| 11 | 37.428 | 5.23 | 1.717 / 48.1 | element 7 |
| 12 | 99.739 | 59.22 | air |  |
| 13 | 42.298 | 21.26 | 1.49782 / 82.3 | element 8 |
| 14 | 49.126 | 8.6 | air |  |
| 15 | 124.928 | 8 | 1.51454 / 54.6 | element 9 |
| 16 | -23.509 | 2 | 1.6727 / 32.2 | element 10 |
| 17 | -53.188 | 156.401918 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.7 | mm | 0.395 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 170.49 | mm | 0.682 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 156.402). The
  patent means something else, or the number was misread.
- The space after surface 5, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
