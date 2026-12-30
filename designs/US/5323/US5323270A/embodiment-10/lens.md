# Camera lens, 10 elements, 392.3 mm, f/3.6

- lens: US5323270A/embodiment-10
- source: US5323270A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 392.3
- f_number: 3.6
- half_field_deg: not given
- magnification: -0.1325
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing telephoto lens". It has 10
elements with spherical surfaces only. The focal length is 392.3 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 3377.99 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.626 | 17 | 1.49782 / 82.6 | element 1 |
| 2 | -450.322 | 0.1 | air |  |
| 3 | 155.975 | 16.6 | 1.49782 / 82.6 | element 2 |
| 4 | -1200.804 | 10.1 | air |  |
| 5 | -343.155 | 5.2 | 1.75692 / 31.6 | element 3 |
| 6 | 365.182 | 30.6654 | air |  |
| 7 | 556.699 | 3.5 | 1.49782 / 82.6 | element 4 |
| 8 | -2128.032 | 40.1391 | air |  |
| 9 | -550 | 5.7 | 1.79504 / 28.6 | element 5 |
| 10 | -74.26 | 2.5 | 1.6935 / 53.7 | element 6 |
| 11 | 500.868 | 3.8 | air |  |
| 12 | -215.246 | 2.5 | 1.6935 / 53.7 | element 7 |
| 13 | 88.051 | 29.1828 | air |  |
| 14 | -395.116 | 7.6 | 1.49782 / 82.6 | element 8 |
| 15 | -59.883 | 2.5 | air |  |
| 16 | -63.588 | 2.3 | 1.80458 / 25.5 | element 9 |
| 17 | -99.507 | 2.6 | air |  |
| 18 | -404.339 | 5.4 | 1.74 / 28.2 | element 10 |
| 19 | -130.987 | 204.884 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.3 | mm | 1.57 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 153.591 | mm | 0.614 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 152.905). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.1325, like the distance of the
  image.
- The space after surface 6, 8, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
