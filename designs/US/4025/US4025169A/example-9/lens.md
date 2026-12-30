# Camera lens, 12 elements, 1 mm, f/1.3

- lens: US4025169A/example-9
- source: US4025169A
- example: Example 9 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.3, with a half field of
31 degrees.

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
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.325 | 0.13 | 1.62 | element 1 |
| 2 | 1.42 | 0.3685 | air |  |
| 3 | 4.2 | 0.1367 | 1.625 | element 2 |
| 4 | 1.8 | 0.3322 | air |  |
| 5 | -8 | 0.214 | 1.67 | element 3 |
| 6 | -3 | 0.02 | air |  |
| 7 | 6 | 0.088 | 1.713 | element 4 |
| 8 | 1.108 | 0.4781 | air |  |
| 9 | -1 | 0.12 | 1.67 | element 5 |
| 10 | -1.3 | 0.165 | air |  |
| 11 | 4.5 | 0.4113 | 1.788 | element 6, asphere |
| 12 | -2.429 | 0.206 | air |  |
| 13 | 1.83 | 0.3833 | 1.744 | element 7 |
| 14 | -13.15 | 0.01 | air |  |
| 15 | 5.68 | 0.155 | 1.795 | element 8 |
| 16 | 2.107 | 0.661 | air |  |
| 17 | -3.12 | 0.062 | 1.805 | element 9 |
| 18 | 1.3 | 0.4247 | 1.52 | element 10 |
| 19 | -9.69 | 0.0044 | air |  |
| 20 | 9.69 | 0.1695 | 1.72 | element 11 |
| 21 | -3.55 | 0.004 | air |  |
| 22 | 5.12 | 0.19597 | 1.788 | element 12, asphere |
| 23 | -2.5472 | 1.38442 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1 | -1.3904948E-02 | -1.5325255E-03 |
| 22 | -1 | -4.4054084E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 1.38442 | mm | 0.001 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.769.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The table was read by an AI from the text of the patent and traced before it was taken.
