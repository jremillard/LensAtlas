# Zoom lens, 3 elements, 93.603 mm, f/2.8

- lens: US4451124A/table-1
- source: US4451124A
- example: Table 1, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 93.603
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Carl-Zeiss-Stiftung from the patent "Photographic lens of continuously variable focal
length". It has 3 elements with spherical surfaces only. The focal length is 93.603 mm at f/2.8.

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
| 1 | 421.79 | 3 | 1.7552 / 27.58 | element 1 |
| 2 | 64.47 | 1.8 | air |  |
| 3 | 69.282 | 10.5 | 1.691 / 54.71 | element 2 |
| 4 | -453.14 | 0.1 | air |  |
| 5 | 64.47 | 7 | 1.691 / 54.71 | element 3 |
| 6 | 339.85 | 89.93407 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 93.603 | mm | 0.374 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 28.53 | mm | 0.114 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 89.9341). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
