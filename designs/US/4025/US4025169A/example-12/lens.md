# Camera lens, 13 elements, 1 mm, f/1.25

- lens: US4025169A/example-12
- source: US4025169A
- example: Example 12 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 13 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.25, with a half field of
39 degrees.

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
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.06439 | 0.102379 | 1.62299 | element 1 |
| 2 | 1.2375 | 0.440991 | air |  |
| 3 | 10.38196 | 0.125732 | 1.66846 | element 2 |
| 4 | 2.10356 | 0.262269 | air |  |
| 5 | -9.76062 | 0.201702 | 1.74555 | element 3 |
| 6 | -2.47073 | 0.005522 | air |  |
| 7 | 2.54629 | 0.084891 | 1.54834 | element 4 |
| 8 | 1.11281 | 0.620145 | air |  |
| 9 | -1.18498 | 0.10796 | 1.65843 | element 5 |
| 10 | -2.0736 | 0.016611 | air |  |
| 11 | 7.38277 | 0.494227 | 1.45818 | element 6 |
| 12 | -1.4912 | 0.003862 | air |  |
| 13 | 1.7186 | 0.524953 | 1.744 | element 7 |
| 14 | -8.7979 | 0.042897 | air |  |
| 15 | 2.5224 | 0.164345 | 1.5981 | element 8 |
| 16 | 2.42654 | 0.345369 | air |  |
| 17 | -2.2615 | 0.212701 | 1.62109 | element 9 |
| 18 | -1.87031 | 0.067369 | 1.80518 | element 10 |
| 19 | 0.99891 | 0.280335 | 1.62059 | element 11 |
| 20 | 7.52353 | 0.141992 | air | asphere |
| 21 | -12.94667 | 0.167916 | 1.744 | element 12, asphere |
| 22 | -3.2119 | 0.015969 | air |  |
| 23 | 7.0216 | 0.239763 | 1.78742 | element 13 |
| 24 | -1.72219 | 1.3745 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | -1 | 1.1375238E-01 | -9.1802926E-02 |
| 21 | -1 | -4.4713009E-02 | -6.4523482E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 12 in text.md |
| bf | paraxial focus from the last surface |  | 1.3745 | mm | 0.001 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.800.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The table was read by an AI from the text of the patent and traced before it was taken.
