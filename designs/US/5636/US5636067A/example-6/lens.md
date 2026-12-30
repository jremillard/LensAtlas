# Camera lens, 5 elements, 34.99 mm, f/2.86

- lens: US5636067A/example-6
- source: US5636067A
- example: Example 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34.99
- f_number: 2.86
- half_field_deg: 31.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 34.99 mm at f/2.86, with a half field of 31.35 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d3 | d9 |
|---|---|---|---|
| 1 | infinity | 3.512 | 22.724261 |
| 2 | 310.02 | 3.891 | 27.106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6671 | 5.824 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 67.7778 | 1.001 | 1.64769 / 33.8 | element 2 |
| 3 | 9.7893 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | 23.6675 | 3.931 | 1.788 / 47.38 | element 3 |
| 6 | -10.7243 | 0.9 | 1.56732 / 42.84 | element 4 |
| 7 | 19.3964 | 0.941 | air |  |
| 8 | 72.2365 | 1.495 | 1.56384 / 60.69 | element 5 |
| 9 | -219.9894 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.8652E-05 | -2.1199E-07 | 4.6586E-10 | -1.5993E-11 |
| 9 | 0 | 4.2343E-05 | -7.5704E-07 | 1.8309E-08 | -7.132E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.99 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.72 | mm | 0.0909 | printed | lens table of Example 6 in text.md |
| magnification_2 | magnification | position 2 | -0.125 |  | 0.0013 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
