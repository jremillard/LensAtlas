# Camera lens, 13 elements, 1 mm, f/1.25

- lens: US4025169A/example-13
- source: US4025169A
- example: Example 13 in text.md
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
It has 13 elements and 1 aspheric surface. The focal length is 1 mm at f/1.25, with a half field of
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
| 1 | 2.592 | 0.117052 | 1.62299 | element 1 |
| 2 | 1.32769 | 0.418691 | air |  |
| 3 | 6.22602 | 0.117974 | 1.62354 | element 2 |
| 4 | 1.63444 | 0.288116 | air |  |
| 5 | -36.16198 | 0.232183 | 1.66946 | element 3 |
| 6 | -2.7897 | 0.004672 | air |  |
| 7 | 3.77575 | 0.089881 | 1.71321 | element 4 |
| 8 | 1.17608 | 0.531844 | air |  |
| 9 | -1.11123 | 0.186795 | 1.73764 | element 5 |
| 10 | -1.49128 | 0.009011 | air |  |
| 11 | 4.2187 | 0.41196 | 1.7327 | element 6 |
| 12 | -2.04042 | 0.013735 | air |  |
| 13 | 1.43571 | 0.667893 | 1.744 | element 7 |
| 14 | 4.91662 | 0.051485 | air |  |
| 15 | 12.5444 | 0.10487 | 1.75644 | element 8 |
| 16 | 1.34195 | 0.322004 | air |  |
| 17 | infinity | 0.156762 | 1.54814 | element 9, asphere |
| 18 | -3.11895 | 0.079336 | air |  |
| 19 | -2.84169 | 0.074429 | 1.80518 | element 10 |
| 20 | 1.69106 | 0.320337 | 1.51009 | element 11 |
| 21 | -2.06825 | 0.00378 | air |  |
| 22 | -21.43097 | 0.171855 | 1.71328 | element 12 |
| 23 | -2.4744 | 0.004522 | air |  |
| 24 | -30.57726 | 0.17609 | 1.71368 | element 13 |
| 25 | -1.93341 | 1.3776 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -1 | -1.9841317E-01 | -2.1897347E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 13 in text.md |
| bf | paraxial focus from the last surface |  | 1.3776 | mm | 0.001 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.800.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The flat surface R6a is aspheric (c1 = 0).
- The table was read by an AI from the text of the patent and traced before it was taken.
