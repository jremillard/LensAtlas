# Camera lens, 7 elements, 1 mm, f/1.6

- lens: US4537476A/lens-table-1
- source: US4537476A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Retro-focus type wide angle lens". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/1.6, with a half field of 33
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.6308 | 0.1146 | 1.60311 / 60.7 | element 1 |
| 2 | 0.8104 | 0.5078 | air |  |
| 3 | infinity | 0.4012 | 1.7077 / 27.8 | element 2 |
| 4 | -8.1556 | 0.0229 | air |  |
| 5 | 2.2008 | 0.3508 | 1.6779 / 55.3 | element 3 |
| 6 | -2.2008 | 0.2292 | air |  |
| 7 | 1.0374 | 0.447 | 1.72 / 43.7 | element 4 |
| 8 | -1.0374 | 0.1146 | 1.76182 / 26.6 | element 5 |
| 9 | 0.6774 | 0.1949 | air |  |
| 10 | infinity | 0.2292 | 1.7725 / 49.6 | element 6 |
| 11 | -1.7767 | 0.0229 | air |  |
| 12 | 1.7767 | 0.2292 | 1.7725 / 49.6 | element 7 |
| 13 | infinity | 0.689387 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.6824 | mm | 0.006 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.689387). The
  patent means something else, or the number was misread.
