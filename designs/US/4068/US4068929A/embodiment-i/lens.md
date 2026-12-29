# Telephoto lens, 7 elements, 286.3 mm, f/4

- lens: US4068929A/embodiment-i
- source: US4068929A
- example: Embodiment I, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 286.3
- f_number: 4
- half_field_deg: 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 286.3 mm at f/4, with a half field
of 4.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.622 | 26.63 | 1.43387 / 95.1 | element 1 |
| 2 | -175.716 | 13.88 | air |  |
| 3 | -139.524 | 5.92 | 1.7859 / 44.1 | element 2 |
| 4 | 2217.866 | 9.9 | air |  |
| 5 | 166.212 | 15.84 | 1.48749 / 70.1 | element 3 |
| 6 | -1016.657 | 73.26 | air |  |
| 7 | 41.348 | 5.5 | 1.7 / 56.3 | element 4 |
| 8 | -151.406 | 0.97 | air |  |
| 9 | -130.593 | 1 | 1.72151 / 29.2 | element 5 |
| 10 | 178.858 | 0.97 | air |  |
| 11 | 300.489 | 4.5 | 1.72151 / 29.2 | element 6 |
| 12 | -51.557 | 1 | 1.6935 / 53.3 | element 7 |
| 13 | 31.571 | 100.596285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 286.3 | mm | 1.15 | printed | lens table of Embodiment I in text.md |
| bf | paraxial focus from the last surface of the table |  | -53.1 | mm | 0.212 | printed | lens table of Embodiment I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 100.596). The
  patent means something else, or the number was misread.
