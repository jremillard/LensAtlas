# Camera lens, 6 elements, 29.011 mm, f/2.88

- lens: US9465195B2/example-8
- source: US9465195B2
- example: Example 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.011
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and one aspheric surface. The focal length is 29.011 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.3821 | 3.3 | 1.882997 / 40.76 | element 1 |
| 2 | -27.1565 | 0.81 | 1.755199 / 27.51 | element 2 |
| 3 | 25.0807 | 2.5 | air |  |
| 4 | infinity | 3.08 | air | stop |
| 5 | -18.0434 | 1.2 | 1.519992 / 64.23 | element 3, asphere |
| 6 | -134.7771 | 1.19 | air |  |
| 7 | -36.4424 | 3.2 | 1.882997 / 40.76 | element 4 |
| 8 | -9.8999 | 2.16 | air |  |
| 9 | -10.2506 | 0.85 | 1.761821 / 26.52 | element 5 |
| 10 | 145.041 | 2.87 | air |  |
| 11 | 39.7785 | 4.86 | 1.834807 / 42.71 | element 6 |
| 12 | -51.6599 | 2.5 | air |  |
| 13 | infinity | 2.8 | 1.55 / 55 |  |
| 14 | infinity | 6.187629 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -3.05557335E-04 | -2.89028875E-05 | -1.01206948E-04 | 2.19702791E-05 | -1.37990575E-05 | 6.4452398E-06 | -1.39791401E-06 |

| surface | A10 |
|---|---|
| 5 | 1.09741262E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.011 | mm | 0.116 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
