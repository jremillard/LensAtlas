# Camera lens, 13 elements, 1 mm, f/1.35

- lens: US4025169A/example-7
- source: US4025169A
- example: Example 7 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.35
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 13 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.35, with a half field of
30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.35 | 0.09 | 1.62 | element 1 |
| 2 | 8.41 | 0.01 | air |  |
| 3 | 8.41 | 0.05 | 1.625 | element 2 |
| 4 | 1.4 | 0.3613 | air |  |
| 5 | 4.21 | 0.08 | 1.625 | element 3 |
| 6 | 1.78 | 0.3205 | air |  |
| 7 | -8.41 | 0.2109 | 1.67 | element 4 |
| 8 | -2.81 | 0.0197 | air |  |
| 9 | 5.89 | 0.088 | 1.713 | element 5 |
| 10 | 1.108 | 0.485 | air |  |
| 11 | -0.9906 | 0.1189 | 1.662 | element 6 |
| 12 | -1.2803 | 0.1647 | air |  |
| 13 | 4.8876 | 0.4167 | 1.788 | element 7, asphere |
| 14 | -2.2904 | 0.2058 | air |  |
| 15 | 1.89 | 0.371 | 1.744 | element 8 |
| 16 | -13.203 | 0.0097 | air |  |
| 17 | 5.6822 | 0.1554 | 1.794 | element 9 |
| 18 | 2.1055 | 0.6609 | air |  |
| 19 | -3.12 | 0.065 | 1.805 | element 10 |
| 20 | 1.1784 | 0.3148 | 1.51 | element 11 |
| 21 | -6.0511 | 0.0044 | air |  |
| 22 | 10.25 | 0.1697 | 1.721 | element 12 |
| 23 | -3.4884 | 0.0044 | air |  |
| 24 | 5.12 | 0.196 | 1.787 | element 13, asphere |
| 25 | -2.543163 | 1.38483 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | -1 | -1.3904948E-02 | -1.5325255E-03 |
| 24 | -1 | -4.4054084E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 1.38483 | mm | 0.001 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.741.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The thickness d1a is printed as 0.900 in the description and 0.09 in the claim. Used: 0.09, which
  gives the printed focal length and image distance exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
