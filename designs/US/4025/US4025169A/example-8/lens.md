# Camera lens, 13 elements, 1 mm, f/1.33

- lens: US4025169A/example-8
- source: US4025169A
- example: Example 8 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.33
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 13 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.33, with a half field of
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
| 1 | 2.336 | 0.1309 | 1.623 | element 1 |
| 2 | 1.432 | 0.3686 | air |  |
| 3 | 4.212 | 0.1366 | 1.624 | element 2 |
| 4 | 1.728 | 0.3222 | air |  |
| 5 | -9.305 | 0.214 | 1.641 | element 3 |
| 6 | -2.823 | 0.0196 | air |  |
| 7 | 5.893 | 0.0878 | 1.713 | element 4 |
| 8 | 1.108 | 0.4851 | air |  |
| 9 | -0.989 | 0.1188 | 1.661 | element 5 |
| 10 | -1.278 | 0.1647 | air |  |
| 11 | 4.887 | 0.116 | 1.788 | element 6, asphere |
| 12 | infinity | 0.06819 | air |  |
| 13 | infinity | 0.1788 | 1.788 | element 7 |
| 14 | -2.29 | 0.18821 | air |  |
| 15 | 1.89 | 0.371 | 1.744 | element 8 |
| 16 | -13.2 | 0.0096 | air |  |
| 17 | 5.682 | 0.1554 | 1.795 | element 9 |
| 18 | 2.105 | 0.661 | air |  |
| 19 | -3.121 | 0.0648 | 1.805 | element 10 |
| 20 | 1.179 | 0.3147 | 1.51 | element 11 |
| 21 | -6.05 | 0.0044 | air |  |
| 22 | 9.305 | 0.15 | 1.72 | element 12 |
| 23 | -3.606 | 0.0052 | air |  |
| 24 | 5.12012 | 0.196 | 1.788 | element 13, asphere |
| 25 | -2.547 | 1.38445 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1 | -1.3904948E-02 | -1.5325255E-03 |
| 24 | -1 | -4.4054084E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 1.38445 | mm | 0.001 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.752.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The table was read by an AI from the text of the patent and traced before it was taken.
