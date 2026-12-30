# Zoom lens, 7 elements, 5.1 mm, f/2.6

- lens: US7957071B2/embodiment-4
- source: US7957071B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 2.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Focus adjustment method of zoom lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 5.1 mm at f/2.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.762 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 6.964 | 3 | air |  |
| 3 | 58.372 | 0.8 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 27.33 | 0.1 | air | asphere |
| 5 | 15.729 | 1.4 | 1.94595 / 18 | element 3 |
| 6 | 27.891 | 17.77 | air |  |
| 7 | 6.173 | 1.98 | 1.58989 / 66.8 | element 4, asphere |
| 8 | -19.384 | 0.1 | air | asphere |
| 9 | 7.016 | 1.72 | 1.7725 / 49.6 | element 5 |
| 10 | -12.396 | 1 | 1.8061 / 33.3 | element 6 |
| 11 | 3.537 | 3.73 | air |  |
| 12 | 32.79 | 2 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -13.104 | 2.52 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.60332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -1.2253E-03 | 4.937E-05 | -6.5575E-07 |
| 4 | -1 | -1.3716E-03 | 5.1331E-05 | -7.9703E-07 |
| 7 | -1 | 1.3698E-06 | 9.698E-06 | -8.3521E-07 |
| 8 | -1 | 1.4378E-04 | 1.3208E-05 | -1.4593E-06 |
| 12 | -1 | -1.581E-04 | 3.8927E-05 | -1.1704E-06 |
| 13 | -1 | 3.2188E-05 | 1.1336E-05 | 6.7536E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.60332). The
  patent means something else, or the number was misread.
- The space after surface 6, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
