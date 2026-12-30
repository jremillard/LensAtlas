# Endoscope objective, 5 elements, 1.2 mm, f/8

- lens: US7379252B2/embodiment-2
- source: US7379252B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.2
- f_number: 8
- half_field_deg: 70.1
- magnification: -0.116
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by PENTAX Corporation from the patent "Endoscope objective lens system". It
has 5 elements with spherical surfaces only. The focal length is 1.2 mm at f/8, with a half field of
70.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 9.98549 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.402 | 1.883 / 40.8 | element 1 |
| 2 | 0.748 | 0.18 | air |  |
| 3 | 2.265 | 0.64 | 1.92286 / 18.9 | element 2 |
| 4 | infinity | 0.063 | air |  |
| 5 | -3.107 | 0.745 | 1.7725 / 49.6 | element 3 |
| 6 | -0.856 | 0.3 | air |  |
| 7 | -8.485 | 0.25 | 1.92286 / 18.9 | element 4 |
| 8 | 2.631 | 0.073 | air |  |
| 9 | 4.662 | 1.06 | 1.7725 / 49.6 | element 5 |
| 10 | -1.862 | 1.123 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.3 | air |  |
| 13 | infinity | 0.3 | 1.53113 / 62.4 |  |
| 14 | infinity | 0.048374 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -0.0906929). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.116, like the distance of the
  image.
