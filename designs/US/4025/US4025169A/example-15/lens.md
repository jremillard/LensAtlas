# Camera lens, 13 elements, 1 mm, f/1.25

- lens: US4025169A/example-15
- source: US4025169A
- example: Example 15 in text.md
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
| 1 | 3.42199 | 0.104456 | 1.62299 / 58.06 | element 1 |
| 2 | 1.3332 | 0.415587 | air |  |
| 3 | 8.84707 | 0.124974 | 1.62299 / 58.06 | element 2 |
| 4 | 1.9242 | 0.269348 | air |  |
| 5 | -14.22209 | 0.211897 | 1.71736 / 29.52 | element 3 |
| 6 | -2.47531 | 0.011192 | air |  |
| 7 | 3.11656 | 0.090653 | 1.744 / 44.77 | element 4 |
| 8 | 1.21412 | 0.562944 | air |  |
| 9 | -1.06668 | 0.111544 | 1.7618 / 26.95 | element 5 |
| 10 | -1.38211 | 0.003731 | air |  |
| 11 | 5.66302 | 0.393949 | 1.6779 / 55.2 | element 6 |
| 12 | -1.76505 | 0.007088 | air |  |
| 13 | 1.46325 | 0.503628 | 1.744 / 44.77 | element 7, asphere |
| 14 | 5.66302 | 0.18541 | 1.62004 / 36.37 | element 8 |
| 15 | 1.30473 | 0.520789 | air |  |
| 16 | -8.11401 | 0.253306 | 1.63854 / 55.38 | element 9 |
| 17 | -2.28707 | 0.133182 | 1.80518 / 25.43 | element 10 |
| 18 | 1.38211 | 0.207047 | 1.58913 / 61.24 | element 11 |
| 19 | 11.79684 | 0.003731 | air |  |
| 20 | 2.4933 | 0.176456 | 1.78831 / 47.37 | element 12 |
| 21 | 17.30998 | 0.017907 | air | asphere |
| 22 | 6.82834 | 0.239503 | 1.78831 / 47.37 | element 13 |
| 23 | -1.65421 | 1.37384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1 | 3.3887542E-02 | 7.0454329E-04 | 2.5439721E-04 |
| 21 | -1 | 1.175300E-01 | -1.0769779E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 15 in text.md |
| bf | paraxial focus from the last surface |  | 1.37384 | mm | 0.001 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Term c_2 of surface 21 is printed as "+1,17 3002" in the table and as +1,175 3002 in claim 20. The
  value of the claim is used; the table has lost a digit.
- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.800.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The table was read by an AI from the text of the patent and traced before it was taken.
