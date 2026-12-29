# Camera lens, 12 elements, 30.9 mm, f/4.28

- lens: US5748383A/embodiment-1
- source: US5748383A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 4.28
- half_field_deg: 36.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements and 2 aspheric surfaces. The focal length is 30.9 mm at f/4.28, with a half field of 36.25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.5078 | 5.4529 | 1.48749 / 70.45 | element 1 |
| 2 | -55.2266 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -113.7644 | 1.3329 | air |  |
| 4 | -74.5157 | 0.9694 | 1.8042 / 46.51 | element 3 |
| 5 | 14.7591 | 3.4674 | air |  |
| 6 | 19.1638 | 4.2412 | 1.71736 / 29.5 | element 4 |
| 7 | -21.9421 | 0.9694 | 1.835 / 42.97 | element 5 |
| 8 | 96.1461 | 7.2489 | air |  |
| 9 | 139.1311 | 1.8176 | 1.6228 / 56.93 | element 6 |
| 10 | -25.7861 | 1.2118 | air |  |
| 11 | infinity | 3.4992 | air | stop |
| 12 | -13.4641 | 2.4235 | 1.48749 / 70.45 | element 7 |
| 13 | -11.1444 | 0.9694 | 1.84666 / 23.83 | element 8 |
| 14 | -25.4463 | 0.1212 | air |  |
| 15 | 50.7008 | 3.0294 | 1.5168 / 64.2 | element 9, asphere |
| 16 | -12.5596 | 18.1965 | air | asphere |
| 17 | -79.9123 | 3.1162 | 1.80518 / 25.46 | element 10 |
| 18 | -23.2642 | 0.1212 | air |  |
| 19 | -53.8623 | 1.2118 | 1.7725 / 49.61 | element 11 |
| 20 | 186.7832 | 5.2044 | air |  |
| 21 | -14.3495 | 1.4541 | 1.835 / 42.97 | element 12 |
| 22 | -63.8978 | 7.619083 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.6042 | 4.7314E-06 | -3.61077E-07 | -5.45939E-09 | 2.94834E-10 |
| 16 | -0.2817 | 5.14723E-05 | 1.96845E-07 | -1.73463E-08 | 3.96586E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.8998 | mm | 0.124 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.5734 | mm | 0.0303 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 7.61908). The
  patent means something else, or the number was misread.
- The space after surface 3, 8, 11, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
