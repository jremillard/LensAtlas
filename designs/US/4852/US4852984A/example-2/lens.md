# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4852984A/example-2
- source: US4852984A
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 11 elements and one aspheric surface. The focal length is 100 mm at f/1.4, with a half field of
16.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 4.56 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.97 | 10.24 | 1.62299 / 58.2 | element 1 |
| 2 | -757.79 | 0.21 | air |  |
| 3 | 97.03 | 8.42 | 1.6968 / 55.5 | element 2 |
| 4 | 338.97 | 0.21 | air |  |
| 5 | 53.01 | 14.03 | 1.744 / 44.8 | element 3, asphere |
| 6 | 168.36 | 2.1 | 1.78472 / 25.7 | element 4 |
| 7 | 43.02 | 9.82 | air |  |
| 8 | 301.89 | 2.1 | 1.5725 / 57.8 | element 5 |
| 9 | 50.4 | 9.12 | air |  |
| 10 | -66.22 | 2.1 | 1.53172 / 48.9 | element 6 |
| 11 | 126.27 | 7.02 | 1.7495 / 35.3 | element 7 |
| 12 | -120.13 | 21.74 | air |  |
| 13 | -46.66 | 2.1 | 1.80518 / 25.4 | element 8 |
| 14 | -1122.45 | 10.52 | 1.804 / 46.6 | element 9 |
| 15 | -65.15 | 0.28 | air |  |
| 16 | -636.65 | 5.33 | 1.804 / 46.6 | element 10 |
| 17 | -87.56 | 0.28 | air |  |
| 18 | 93.72 | 7.02 | 1.6968 / 55.5 | element 11 |
| 19 | -1674.7 | 53.758748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.718E-08 | 3.568E-11 | -6.291E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
