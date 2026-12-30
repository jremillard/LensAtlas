# Camera lens, 10 elements, 36 mm, f/1.85

- lens: US10802246B2/lens-table-5
- source: US10802246B2
- example: Lens table 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 1.85
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 10 elements and one aspheric surface. The focal length is 36 mm at f/1.85, with a half field
of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -135.292 | 1 | 1.80809 / 22.8 | element 1 |
| 2 | 34.426 | 6.07 | air |  |
| 3 | 71.397 | 3.91 | 1.90043 / 37.4 | element 2 |
| 4 | -50.803 | 0.67 | air |  |
| 5 | -46.367 | 1 | 1.48749 / 70.2 | element 3 |
| 6 | 19.477 | 6.2 | 1.90043 / 37.4 | element 4 |
| 7 | 231.713 | 4.35 | air |  |
| 8 | infinity | 3.93 | air | stop |
| 9 | 59.885 | 2.22 | 1.6968 / 55.5 | element 5 |
| 10 | -868.147 | 4.02 | air |  |
| 11 | -52.901 | 5.28 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -12 | 0.8 | 1.85478 / 24.8 | element 7 |
| 13 | 77.309 | 5.41 | air |  |
| 14 | 608.518 | 6.96 | 1.91082 / 35.3 | element 8 |
| 15 | -27.871 | 2.52 | air |  |
| 16 | -86.302 | 2.23 | 2.001 / 29.1 | element 9 |
| 17 | -54.807 | 11.58 | air |  |
| 18 | -30.478 | 1.6 | 1.85478 / 24.8 | element 10 |
| 19 | -59.303 | 11.557874 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.5224E-05 | -1.53805E-08 | -2.09324E-10 | 1.6032E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Lens table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 35.68 | mm | 0.143 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 11.5579). The
  patent means something else, or the number was misread.
- The space after surface 15 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
