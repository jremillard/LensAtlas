# Camera lens, 5 elements, 5.6 mm, f/2.86

- lens: US6747814B2/table-5
- source: US6747814B2
- example: Table 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 2.86
- half_field_deg: 31.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nidec Copal Corporation from the patent "Wide-angle lens". It has 5 elements and 2
aspheric surfaces. The focal length is 5.6 mm at f/2.86, with a half field of 31.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.955 | 0.8 | 1.69700 / 48.5 | element 1 |
| 2 | 3.315 | 0.7 | air |  |
| 3 | 16.137 | 1.8 | 1.84666 / 23.8 | element 2 |
| 4 | -7.746 | 0.7 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -4.056 | 0.8 | 1.92286 / 20.9 | element 3 |
| 7 | 37.211 | 2.7 | 1.71300 / 53.9 | element 4 |
| 8 | -3.844 | 0.3 | air |  |
| 9 | 10.819 | 2 | 1.60602 / 57.4 | element 5, asphere |
| 10 | -27.292 | 5.049 | air | asphere |
| 11 | infinity | 2.254 | 1.51680 / 64.2 |  |
| 12 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -3.96405 | -1.18129E-03 | 7.14737E-05 | 4.06249E-06 | -3.3812E-07 |
| 10 | 10.28667 | -7.29659E-04 | 2.49458E-05 | 1.16635E-05 | -6.47454E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.0224 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.00 | mm | 0.02 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image distance fits the printed back focus of 7.54 mm, converted to air, as well.
