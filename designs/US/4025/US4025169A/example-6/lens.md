# Camera lens, 14 elements, 1 mm, f/1.37

- lens: US4025169A/example-6
- source: US4025169A
- example: Example 6 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.37
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 14 elements and 1 aspheric surface. The focal length is 1 mm at f/1.37, with a half field of
35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6 | 0.162 | 1.62 | element 1 |
| 2 | 4.22 | 0.03 | air |  |
| 3 | 4.22 | 0.078 | 1.63 | element 2 |
| 4 | 1.305 | 0.499 | air |  |
| 5 | 6.2 | 0.09 | 1.62 | element 3 |
| 6 | 1.63 | 0.294 | air |  |
| 7 | -36.01 | 0.232 | 1.67 | element 4 |
| 8 | -2.79 | 0.003 | air |  |
| 9 | 3.76 | 0.0908 | 1.713 | element 5 |
| 10 | 1.18 | 0.534 | air |  |
| 11 | -1.11 | 0.186 | 1.74 | element 6 |
| 12 | -1.49 | 0.01 | air |  |
| 13 | 4.22 | 0.411 | 1.73 | element 7 |
| 14 | -2.03 | 0.013 | air |  |
| 15 | 1.437 | 0.667 | 1.744 | element 8 |
| 16 | 4.917 | 0.052 | air |  |
| 17 | 12.55 | 0.105 | 1.756 | element 9 |
| 18 | 1.342 | 0.32 | air |  |
| 19 | infinity | 0.157 | 1.548 | element 10, asphere |
| 20 | -3.119 | 0.079 | air |  |
| 21 | -2.837 | 0.075 | 1.805 | element 11 |
| 22 | 1.691 | 0.32 | 1.51 | element 12 |
| 23 | -2.068 | 0.004 | air |  |
| 24 | -21.43 | 0.172 | 1.713 | element 13 |
| 25 | -2.47 | 0.004 | air |  |
| 26 | -29.95 | 0.175 | 1.713 | element 14 |
| 27 | -1.932329 | 1.37816 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 19 | -1 | -1.9841448E-01 | -2.1897588E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.37816 | mm | 0.001 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.730.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The flat surface R6a is aspheric (c1 = 0).
- The table was read by an AI from the text of the patent and traced before it was taken.
