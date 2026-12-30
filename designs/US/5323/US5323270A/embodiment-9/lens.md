# Camera lens, 11 elements, 294 mm, f/2.9

- lens: US5323270A/embodiment-9
- source: US5323270A
- example: Embodiment 9, in text.md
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

- Object at a distance of 2367.49 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.164 | 14.4 | 1.49782 / 82.6 | element 1 |
| 2 | 13032.974 | 1.8 | air |  |
| 3 | 116.641 | 16.8 | 1.49782 / 82.6 | element 2 |
| 4 | -416.673 | 4.1 | air |  |
| 5 | -336.065 | 4.7 | 1.7495 / 35.2 | element 3 |
| 6 | 424.016 | 33.5998 | air |  |
| 7 | 83.576 | 3.5 | 1.6968 / 55.5 | element 4 |
| 8 | 39.318 | 13.9 | 1.48749 / 70.4 | element 5 |
| 9 | 184.818 | 5.0165 | air |  |
| 10 | -9945 | 6.6 | 1.80384 / 33.9 | element 6 |
| 11 | -79.352 | 2.3 | 1.56384 / 60.7 | element 7 |
| 12 | 101.693 | 4.6 | air |  |
| 13 | -144.133 | 2.3 | 1.6516 / 58.5 | element 8 |
| 14 | 69.797 | 15.8316 | air |  |
| 15 | 153.126 | 7.6 | 1.5186 / 69.9 | element 9 |
| 16 | -63.142 | 2.5 | air |  |
| 17 | -50.501 | 2.3 | 1.80518 / 25.4 | element 10 |
| 18 | -260.388 | 8.7 | air |  |
| 19 | -512.873 | 5.4 | 1.74077 / 27.6 | element 11 |
| 20 | -67.461 | 155.944 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 114.9362 | mm | 0.46 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 114.256). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.1418, like the distance of the
  image.
- The space after surface 6, 9, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
