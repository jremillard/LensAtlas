# Camera lens, 7 elements, 18.3 mm, f/2.85

- lens: US9465192B2/example-1
- source: US9465192B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.85
- half_field_deg: 38.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging optical system, camera device and
mobile information terminal device". It has 7 elements and 2 aspheric surfaces. The focal length is
18.3 mm at f/2.85, with a half field of 38.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.168 | 0.8 | 1.51633 / 64.06 | element 1 |
| 2 | 13.509 | 1.93 | air | asphere |
| 3 | -21.711 | 0.84 | 1.64769 / 33.79 | element 2 |
| 4 | infinity | 0.1 | air |  |
| 5 | 16.633 | 0.8 | 1.84666 / 23.78 | element 3 |
| 6 | 10.692 | 2.26 | 1.883 / 40.76 | element 4 |
| 7 | -32.089 | 1.51 | air |  |
| 8 | infinity | 0.99 | air | stop |
| 9 | 14.742 | 2.85 | 1.883 / 40.76 | element 5 |
| 10 | -8.6 | 0.6 | 1.68893 / 31.07 | element 6 |
| 11 | 12.507 | 1.8 | air |  |
| 12 | -12.811 | 1.2 | 1.81 / 40.99 | element 7 |
| 13 | -14.06 | 10.23566 | air | asphere |
| 14 | infinity | 1.5 | 1.52301 / 58.59 |  |
| 15 | infinity | 1 | 1.54 / 60 |  |
| 16 | infinity | 1.37 | air |  |
| 17 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 18 | infinity | 0.499995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.6575 | 7.7887E-05 | -3.02515E-06 | 1.8397E-07 | -4.88835E-09 |
| 13 | -1.82416 | 1.794E-04 | 5.52949E-06 | 4.13662E-08 | 8.00503E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
