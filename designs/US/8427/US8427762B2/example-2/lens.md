# Camera lens, 9 elements, 85 mm, f/1.8

- lens: US8427762B2/example-2
- source: US8427762B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 9 elements and one aspheric surface. The focal length is 85 mm
at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.977 | 2.36 | 1.84666 / 23.9 | element 1 |
| 2 | 1560.254 | 0.2 | air |  |
| 3 | 47.954 | 7.17 | 1.56907 / 71.3 | element 2 |
| 4 | 1255.15 | 0.15 | air |  |
| 5 | 32.139 | 7.6 | 1.56907 / 71.3 | element 3 |
| 6 | 226.918 | 0.15 | air |  |
| 7 | 369.606 | 1.88 | 1.71736 / 29.5 | element 4 |
| 8 | 27.048 | 8.52 | air |  |
| 9 | infinity | 3.82 | air | stop |
| 10 | -72.482 | 2.06 | 1.84666 / 23.9 | element 5 |
| 11 | -38.716 | 1.34 | 1.53172 / 48.8 | element 6 |
| 12 | 37.918 | 16.56 | air |  |
| 13 | -226.944 | 1.64 | 1.71736 / 29.5 | element 7 |
| 14 | 34.288 | 11.2 | 1.804 / 46.6 | element 8 |
| 15 | -820.164 | 0.49 | air |  |
| 16 | 70.556 | 5.53 | 1.83481 / 42.7 | element 9, asphere |
| 17 | -118.727 | 42.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 16 | 0 | -8.12983E-07 | -1.01491E-09 | -2.18565E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.34 | mm | 0.169 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
