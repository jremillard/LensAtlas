# Camera lens, 4 elements, 100 mm, f/5

- lens: US5969883A/example-2
- source: US5969883A
- example: Example 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 17
- magnification: -0.11024
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and optical apparatus
using the same". It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/5, with
a half field of 17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 928.905 from surface 1.
- Stop: 17.1255 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.769 | 9.718 | 1.85555 / 32.4 | element 1 |
| 2 | 86.371 | 2.915 | air |  |
| 3 | 29.635 | 11.661 | 1.85413 / 43.7 | element 2 |
| 4 | 76.339 | 0.967 | air |  |
| 5 | 80.193 | 2.74 | 1.85136 / 22.8 | element 3 |
| 6 | 16.109 | 34.251 | air |  |
| 7 | -241.352 | 15.548 | 1.56054 / 66 | element 4, asphere |
| 8 | -31.706 | 59.840887 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.00042 | 6.352721E-09 | -1.346192E-10 | -4.937747E-14 | 1.79863E-17 |
| 8 | -0.2702617 | 7.780146E-09 | 1.064193E-10 | 8.590488E-14 | 2.314242E-18 |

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
- The patent prints K = 7.297383 for surface 8, where 1 is a sphere. With this number the light on
  the axis does not meet: the blur is 0.2 mm. With 0.7297383, the same digits with another decimal
  point, it is 0.001 mm at F/5, so K = 0.7297383 - 1 is taken here.
- The patent prints 1 + K. The table has K.
- The patent prints the magnification, -0.11024, and no object distance. The object distance was
  calculated from it.
