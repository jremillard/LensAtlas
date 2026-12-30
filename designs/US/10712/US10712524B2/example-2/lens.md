# Camera lens, 12 elements, 85 mm, f/1.24

- lens: US10712524B2/example-2
- source: US10712524B2
- example: Example 2, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.24
- half_field_deg: 14.28
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including same". It has 12 elements and 3 aspheric surfaces. The focal length is 85 mm at f/1.24,
with a half field of 14.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.28 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.371 | 3.33 | 1.84666 / 23.9 | element 1 |
| 2 | 222.042 | 0.22 | air |  |
| 3 | 69.664 | 0 | 2.31872 / 13.4 | element 2, asphere |
| 4 | 69.664 | 9.9 | 1.497 / 81.5 | element 3, asphere |
| 5 | -77761.066 | 0.15 | air |  |
| 6 | 40.105 | 12.21 | 1.59522 / 67.7 | element 4 |
| 7 | 159.244 | 0 | air |  |
| 8 | 159.244 | 2.89 | 1.72047 / 34.7 | element 5 |
| 9 | 30.35 | 6.08 | air |  |
| 10 | 67.763 | 6.76 | 1.7725 / 49.6 | element 6 |
| 11 | -692.244 | 0 | air |  |
| 12 | -692.244 | 3.65 | 1.72047 / 34.7 | element 7 |
| 13 | 33.652 | 8.02 | air |  |
| 14 | infinity | 7.85 | air | stop |
| 15 | -35.775 | 1.95 | 1.6727 / 32.1 | element 8 |
| 16 | 63.478 | 10.17 | 1.881 / 40.1 | element 9 |
| 17 | -50.818 | 0.15 | air |  |
| 18 | 247.394 | 4.15 | 1.854 / 40.4 | element 10 |
| 19 | -137.022 | 0 | air | asphere |
| 20 | 257.38 | 2.03 | 1.71736 / 29.5 | element 11 |
| 21 | 74.361 | 3.5 | 1.881 / 40.1 | element 12 |
| 22 | 602.285 | 40.267307 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.02307E-07 | -6.39223E-11 | -4.11373E-14 | -1.41683E-17 | 1.44962E-20 | 2.79592E-24 |
| 4 | 0 | -4.02307E-07 | -6.39223E-11 | -4.11373E-14 | -1.41683E-17 | 1.44962E-20 | 2.79592E-24 |
| 19 | 7.88575 | 3.04672E-07 | 3.32275E-10 | -1.04662E-12 | 1.27587E-15 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.7 | mm | 0.159 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 40.2673). The
  patent means something else, or the number was misread.
- The space after surface 19 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
