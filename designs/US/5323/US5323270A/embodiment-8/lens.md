# Camera lens, 11 elements, 294 mm, f/2.9

- lens: US5323270A/embodiment-8
- source: US5323270A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 294
- f_number: 2.9
- half_field_deg: not given
- magnification: -0.1418
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 11
elements with spherical surfaces only. The focal length is 294 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 2367.34 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.124 | 14.4 | 1.49782 / 82.6 | element 1 |
| 2 | 9945 | 0.3 | air |  |
| 3 | 121.736 | 16.8 | 1.49782 / 82.6 | element 2 |
| 4 | -410.068 | 4.1 | air |  |
| 5 | -335.183 | 4.7 | 1.7495 / 35.2 | element 3 |
| 6 | 480.374 | 34.6628 | air |  |
| 7 | 105.825 | 3.5 | 1.6968 / 55.6 | element 4 |
| 8 | 35.452 | 14.4 | 1.59319 / 67.9 | element 5 |
| 9 | 180.758 | 5.134 | air |  |
| 10 | -9945 | 6.6 | 1.80384 / 33.9 | element 6 |
| 11 | -80.453 | 2.3 | 1.58913 / 61 | element 7 |
| 12 | 119.561 | 5.1 | air |  |
| 13 | -172.119 | 2.3 | 1.67025 / 57.5 | element 8 |
| 14 | 65.626 | 15.8406 | air |  |
| 15 | 153.713 | 7.6 | 1.49782 / 82.6 | element 9 |
| 16 | -70.534 | 2.5 | air |  |
| 17 | -54.182 | 2.3 | 1.80458 / 25.5 | element 10 |
| 18 | -174.411 | 9.4 | air |  |
| 19 | -280.977 | 5.4 | 1.74 / 28.2 | element 11 |
| 20 | -67.273 | 155.112 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 114.1141 | mm | 0.456 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 113.429). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.1418, like the distance of the
  image.
- The space after surface 6, 9, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
