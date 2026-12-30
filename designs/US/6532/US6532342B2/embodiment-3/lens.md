# Camera lens, 8 elements, 117 mm, f/2.6

- lens: US6532342B2/embodiment-3
- source: US6532342B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 117
- f_number: 2.6
- half_field_deg: not given
- magnification: -0.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Photographing lens system". It has 8 elements
with spherical surfaces only. The focal length is 117 mm at f/2.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5938.45 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.627 | 6.6 | 1.497 / 81.6 | element 1 |
| 2 | -149.374 | 1.38 | air |  |
| 3 | 43.167 | 9.3 | 1.5924 / 68.3 | element 2 |
| 4 | -245.837 | 0.47 | air |  |
| 5 | -171.834 | 2.76 | 1.62588 / 35.7 | element 3 |
| 6 | 83.284 | 6.04 | air |  |
| 7 | -111.922 | 4.2 | 1.84666 / 23.8 | element 4 |
| 8 | -49.734 | 2 | 1.56013 / 47 | element 5 |
| 9 | 36.364 | 16.3 | air |  |
| 10 | -60.922 | 1.5 | 1.68893 / 31.1 | element 6 |
| 11 | 103.861 | 5.46 | 1.804 / 46.6 | element 7 |
| 12 | -79.647 | 0.2 | air |  |
| 13 | -549.868 | 4.28 | 1.803 / 46.7 | element 8 |
| 14 | -71.583 | 80.9426 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 80.48 | mm | 0.322 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 78.603). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
- The space after surface 6, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
