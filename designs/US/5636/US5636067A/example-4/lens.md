# Camera lens, 6 elements, 28.01 mm, f/3.55

- lens: US5636067A/example-4
- source: US5636067A
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.01
- f_number: 3.55
- half_field_deg: 37.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking lens system". It has 6 elements
and 2 aspheric surfaces. The focal length is 28.01 mm at f/3.55, with a half field of 37.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1543 | 1.707 | 1.816 / 46.62 | element 1, asphere |
| 2 | 13.9417 | 0.399 | air |  |
| 3 | 16.6384 | 1.969 | 1.804 / 46.57 | element 2 |
| 4 | 50.1939 | 0.398 | air |  |
| 5 | 24.7971 | 0.894 | 1.6727 / 32.1 | element 3 |
| 6 | 7.539 | 2.923 | air |  |
| 7 | infinity | 0.999 | air | stop |
| 8 | 29.7771 | 4.34 | 1.7865 / 50 | element 4 |
| 9 | -7.3084 | 1.266 | 1.53256 / 45.91 | element 5 |
| 10 | 22.6143 | 0.703 | air | asphere |
| 11 | 133.1529 | 1.228 | 1.56907 / 71.3 | element 6 |
| 12 | -244.9912 | 18.203557 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.4885E-05 | -9.6042E-07 | 4.6523E-09 | -9.4267E-11 |
| 10 | 0 | 8.0998E-05 | -1.7389E-06 | 5.6148E-08 | -5.0784E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.01 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 18.2 | mm | 0.0728 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
