# Camera lens, 6 elements, 28.01 mm, f/3.55

- lens: US5636067A/example-4
- source: US5636067A
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.01
- f_number: 3.55
- half_field_deg: 37.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking lens system". It has 6 elements
and 2 aspheric surfaces. The focal length is 28.01 mm at f/3.55, with a half field of 37.12 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d12 |
|---|---|---|---|
| 1 | infinity | 2.923 | 18.203557 |
| 2 | 247 | 3.085 | 21.715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1543 | 1.707 | 1.816 / 46.62 | element 1, asphere |
| 2 | 13.9417 | 0.399 | air |  |
| 3 | 16.6384 | 1.969 | 1.804 / 46.57 | element 2 |
| 4 | 50.1939 | 0.398 | air |  |
| 5 | 24.7971 | 0.894 | 1.6727 / 32.1 | element 3 |
| 6 | 7.539 | d6 | air |  |
| 7 | infinity | 0.999 | air | stop |
| 8 | 29.7771 | 4.34 | 1.7865 / 50 | element 4 |
| 9 | -7.3084 | 1.266 | 1.53256 / 45.91 | element 5 |
| 10 | 22.6143 | 0.703 | air | asphere |
| 11 | 133.1529 | 1.228 | 1.56907 / 71.3 | element 6 |
| 12 | -244.9912 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.4885E-05 | -9.6042E-07 | 4.6523E-09 | -9.4267E-11 |
| 10 | 0 | 8.0998E-05 | -1.7389E-06 | 5.6148E-08 | -5.0784E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.01 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 4 in text.md |
| magnification_2 | magnification | position 2 | -0.125 |  | 0.0013 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
