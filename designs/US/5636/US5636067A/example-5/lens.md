# Camera lens, 5 elements, 35.01 mm, f/2.88

- lens: US5636067A/example-5
- source: US5636067A
- example: Example 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 35.01
- f_number: 2.88
- half_field_deg: 31.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 35.01 mm at f/2.88, with a half field of 31.27 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d11 |
|---|---|---|---|
| 1 | infinity | 3.932 | 20.721745 |
| 2 | 310.05 | 4.205 | 25.108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.718 | 5.248 | 1.804 / 46.57 | element 1, asphere |
| 2 | 115.0867 | 0.299 | air |  |
| 3 | 61.734 | 1.169 | 1.68893 / 31.08 | element 2 |
| 4 | 9.1649 | d4 | air |  |
| 5 | infinity | 1.731 | air | stop |
| 6 | 33.5681 | 5.005 | 1.7725 / 49.66 | element 3 |
| 7 | -13.1356 | 0.297 | air |  |
| 8 | -14.4832 | 0.9 | 1.53256 / 45.91 | element 4 |
| 9 | 22.0822 | 1.326 | air | asphere |
| 10 | 63.0683 | 1.651 | 1.56907 / 71.3 | element 5 |
| 11 | -212.3887 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.2914E-05 | -2.3788E-07 | 5.1369E-11 | -1.0904E-11 |
| 9 | 0 | 9.9727E-06 | -1.3171E-07 | 2.1854E-09 | 6.2625E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.01 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.72 | mm | 0.0829 | printed | lens table of Example 5 in text.md |
| magnification_2 | magnification | position 2 | -0.125 |  | 0.0013 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
