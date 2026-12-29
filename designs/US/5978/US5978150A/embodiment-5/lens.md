# Camera lens, 19 elements, 17 mm, f/2.6

- lens: US5978150A/embodiment-5
- source: US5978150A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 2.6
- half_field_deg: 17.92
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 19 elements with spherical
surfaces only. The focal length is 17 mm at f/2.6, with a half field of 17.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.92 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 99.583 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 39.261 | 6.9 | 1.62374 / 47.1 | element 2 |
| 5 | -335.344 | 0.2 | air |  |
| 6 | 33.85 | 4.6 | 1.65844 / 50.8 | element 3 |
| 7 | 78.216 | 3.405 | air |  |
| 8 | 52.841 | 1 | 1.74443 / 49.5 | element 4 |
| 9 | 20.153 | 4.5 | air |  |
| 10 | -62.504 | 1 | 1.77279 / 49.5 | element 5 |
| 11 | 37.515 | 0.2 | air |  |
| 12 | 23.622 | 4.8 | 1.80518 / 25.3 | element 6 |
| 13 | 500 | 1 | 1.744 / 45.3 | element 7 |
| 14 | 24.406 | 48.65 | air |  |
| 15 | 77.436 | 3.2 | 1.49782 / 82.5 | element 8 |
| 16 | -19.5 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -30.337 | 0.2 | air |  |
| 18 | 32.435 | 2.8 | 1.49782 / 82.5 | element 10 |
| 19 | -472.313 | 2.489 | air |  |
| 20 | -64.184 | 2.7 | 1.80518 / 25.3 | element 11 |
| 21 | -17 | 1 | 1.62041 / 60.1 | element 12 |
| 22 | 49.02 | 3.5 | air |  |
| 23 | -15.418 | 1 | 1.74443 / 49.5 | element 13 |
| 24 | 15.3 | 3.2 | 1.79504 / 28.6 | element 14 |
| 25 | -272.887 | 6.31 | air |  |
| 26 | -41.768 | 2.1 | 1.79668 / 45.4 | element 15 |
| 27 | -28.23 | 0.2 | air |  |
| 28 | -80.47 | 1 | 1.80518 / 25.3 | element 16 |
| 29 | 29.443 | 5 | 1.49782 / 82.5 | element 17 |
| 30 | -28.89 | 0.2 | air |  |
| 31 | 56.211 | 3.9 | 1.49782 / 82.5 | element 18 |
| 32 | -60.103 | 0.2 | air |  |
| 33 | 144.157 | 3.8 | 1.49782 / 82.5 | element 19 |
| 34 | -40.06 | 49.10929 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 49.449 | mm | 0.198 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 49.1093). The
  patent means something else, or the number was misread.
- The space after surface 7, 14, 19, 25 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
