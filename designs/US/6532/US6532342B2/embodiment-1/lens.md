# Camera lens, 8 elements, 117 mm, f/2.6

- lens: US6532342B2/embodiment-1
- source: US6532342B2
- example: Embodiment 1, in text.md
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

- Object at a distance of 5931.72 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.332 | 5.75 | 1.72916 / 54.7 | element 1 |
| 2 | -240.546 | 1.01 | air |  |
| 3 | 45.7 | 9.2 | 1.497 / 81.6 | element 2 |
| 4 | -177.826 | 0.23 | air |  |
| 5 | -159.988 | 2.76 | 1.64769 / 33.8 | element 3 |
| 6 | 108.068 | 5.29 | air |  |
| 7 | -144.27 | 4 | 1.84666 / 23.8 | element 4 |
| 8 | -62.674 | 4 | 1.54814 / 45.8 | element 5 |
| 9 | 38.175 | 18.3 | air |  |
| 10 | -39.721 | 1.5 | 1.6727 / 32.1 | element 6 |
| 11 | 303.045 | 5.91 | 1.804 / 46.6 | element 7 |
| 12 | -50.157 | 0.2 | air |  |
| 13 | -366.502 | 4.24 | 1.804 / 46.6 | element 8 |
| 14 | -72.903 | 83.9173 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 83.53 | mm | 0.334 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 81.5774). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
- The space after surface 6, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
