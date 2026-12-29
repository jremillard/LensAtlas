# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US6111703A/embodiment-4
- source: US6111703A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Image pickup optical system". It has 5
elements and one aspheric surface. The focal length is 100 mm at f/2.8.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.944 | 5.55 | 1.741 / 52.64 | element 1 |
| 2 | 71.142 | 3.46 | air |  |
| 3 | -166.874 | 4.57 | 1.68893 / 31.07 | element 2 |
| 4 | 67.222 | 5.99 | air |  |
| 5 | infinity | 1.78 | air | stop |
| 6 | 69.755 | 6.12 | 1.5927 / 35.31 | element 3 |
| 7 | 28.871 | 19.72 | 1.816 / 46.62 | element 4 |
| 8 | -209.557 | 16.44 | air | conic |
| 9 | -24.96 | 3.86 | 1.6398 / 34.46 | element 5 |
| 10 | -37.537 | 52.556574 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.303 | 0 | 0 | 0 | 0 |
| 10 | 0.249 | 2.2272E-06 | 4.27231E-09 | -2.15385E-12 | 6.44233E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
