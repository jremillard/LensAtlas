# Camera lens, 11 elements, 1.384 mm, f/1.97

- lens: US9632290B2/example-1
- source: US9632290B2
- example: Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.384
- f_number: 1.97
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Wide-angle
lens system and imaging apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is
1.384 mm at f/1.97.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.67735 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6931 | 1.5001 | 1.91082 / 35.2 | element 1 |
| 2 | 8.8054 | 2.1148 | air |  |
| 3 | 7.6856 | 1.6666 | 1.5436 / 56 | element 2, asphere |
| 4 | 2.097 | 4.326 | air | asphere |
| 5 | -12.9735 | 0.8994 | 1.5436 / 56 | element 3, asphere |
| 6 | 5.5951 | 1.4555 | air | asphere |
| 7 | 7.8314 | 1.4979 | 1.94595 / 18 | element 4 |
| 8 | -12.6215 | 1.3547 | air |  |
| 9 | infinity | 0.5 | air |  |
| 10 | -42.1331 | 0.7 | 1.94595 / 18 | element 5 |
| 11 | 4.4045 | 0.01 | 1.56732 / 42.8 | element 6 |
| 12 | 4.4045 | 1.6019 | 1.497 / 81.6 | element 7 |
| 13 | -4.156 | 0.1997 | air |  |
| 14 | 7.4604 | 1.9126 | 1.497 / 81.6 | element 8 |
| 15 | -13.0726 | 0.2 | air |  |
| 16 | 8.2437 | 2.1766 | 1.59282 / 68.6 | element 9 |
| 17 | -6.4025 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -6.4025 | 0.6994 | 1.84666 / 23.8 | element 11 |
| 19 | -14.1779 | 1.3 | air |  |
| 20 | infinity | 1.25 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.641022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.68213E-04 | -2.80339E-05 | 6.57944E-07 | -5.79998E-09 | 0 |
| 4 | -1.01719 | 3.06381E-03 | -9.87125E-05 | -1.18547E-05 | 1.78098E-07 | 0 |
| 5 | 4.17038 | 2.94363E-03 | -5.86959E-04 | 5.39093E-05 | -2.26012E-06 | 3.46248E-08 |
| 6 | 0.825318 | 8.96634E-03 | -1.04599E-03 | 2.18732E-04 | -1.30137E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3839 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.64816 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.641022). The
  patent means something else, or the number was misread.
