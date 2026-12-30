# Camera lens, 6 elements, 27.528 mm, f/3.5

- lens: US9170405B2/example-7
- source: US9170405B2
- example: Example 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.528
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 27.528 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.375 | 0.76 | 1.761821 / 26.52 | element 1 |
| 2 | 14.7943 | 2.1 | 1.882997 / 40.76 | element 2 |
| 3 | -27.7403 | 0.2 | air |  |
| 4 | -23.1648 | 1 | 1.690893 / 30.65 | element 3 |
| 5 | 68.6073 | 1.67 | air |  |
| 6 | infinity | 4 | air | stop |
| 7 | -7.6231 | 3.3 | 1.6779 / 54.89 | element 4, asphere |
| 8 | -6.0071 | 4.57 | air | asphere |
| 9 | -9.0209 | 0.85 | 1.805181 / 25.42 | element 5 |
| 10 | -21.2163 | 3.63 | air |  |
| 11 | 30.1303 | 3.7 | 1.882997 / 40.76 | element 6 |
| 12 | 97.8046 | 1.67 | air |  |
| 13 | infinity | 2.8 | 1.55 / 55 |  |
| 14 | infinity | 7.398339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 3.43159624E-03 | -4.3301607E-03 | 1.00695747E-03 | 7.12287743E-04 | -6.71643625E-04 | 1.9776854E-04 | -2.20744279E-05 |
| 8 | 0 | 2.01761949E-03 | -1.15851947E-03 | -1.78716067E-04 | 3.27636597E-04 | -9.25782074E-05 | -1.15243055E-07 | 3.48341041E-06 |

| surface | A10 |
|---|---|
| 7 | 1.57514841E-07 |
| 8 | -4.01597833E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.528 | mm | 0.11 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
