# Camera lens, 11 elements, 98.4 mm, f/8

- lens: US4709997A/embodiment-1
- source: US4709997A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 98.4
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 98.4 mm at f/8.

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
| 1 | 142.19 | 2.63 | 1.71736 / 29.5 | element 1 |
| 2 | 82.533 | 12.74 | 1.49782 / 82.3 | element 2 |
| 3 | -483.867 | 0.1 | air |  |
| 4 | 76.769 | 7 | 1.49782 / 82.3 | element 3 |
| 5 | 203.09 | 2.99 | air |  |
| 6 | 619.932 | 1.42 | 1.59319 / 67.9 | element 4 |
| 7 | 25.832 | 7.08 | air |  |
| 8 | -311.324 | 3.62 | 1.71736 / 29.5 | element 5 |
| 9 | -86.3 | 1.62 | 1.59319 / 67.9 | element 6 |
| 10 | 50.842 | 1.41 | air |  |
| 11 | 37.18 | 4.32 | 1.717 / 48.1 | element 7 |
| 12 | 144.368 | 61.97 | air |  |
| 13 | 41.012 | 6.41 | 1.49782 / 82.3 | element 8 |
| 14 | 178.844 | 7.78 | air |  |
| 15 | 420.448 | 5.43 | 1.51454 / 54.6 | element 9 |
| 16 | 53.028 | 7.61 | air |  |
| 17 | 112.927 | 8.16 | 1.5168 / 64.1 | element 10 |
| 18 | -22.84 | 1.53 | 1.66755 / 42 | element 11 |
| 19 | -52.642 | 160.629578 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.4 | mm | 0.394 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 174.73 | mm | 0.699 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 160.63). The
  patent means something else, or the number was misread.
- The space after surface 5, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
