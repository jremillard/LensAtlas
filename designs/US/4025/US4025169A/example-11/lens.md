# Camera lens, 12 elements, 1 mm, f/1.27

- lens: US4025169A/example-11
- source: US4025169A
- example: Example 11 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.27
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.27, with a half field of
35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.74796 | 0.113696 | 1.62299 | element 1 |
| 2 | 1.38529 | 0.369517 | air |  |
| 3 | 4.72779 | 0.11305 | 1.63282 | element 2 |
| 4 | 1.62153 | 0.336512 | air |  |
| 5 | -9.7613 | 0.251728 | 1.70223 | element 3 |
| 6 | -2.55659 | 0.003873 | air |  |
| 7 | 5.2478 | 0.075885 | 1.59282 | element 4 |
| 8 | 1.14502 | 0.496877 | air |  |
| 9 | -1.08216 | 0.108446 | 1.73174 | element 5 |
| 10 | -1.64005 | 0.031053 | air |  |
| 11 | 8.23292 | 0.379461 | 1.75711 | element 6 |
| 12 | -1.87001 | 0.176652 | air |  |
| 13 | 1.56677 | 0.465503 | 1.744 | element 7 |
| 14 | 233.608 | 0.079057 | air | asphere |
| 15 | 6.15175 | 0.156555 | 1.71941 | element 8 |
| 16 | 1.70231 | 0.59611 | air |  |
| 17 | -5.99853 | 0.089333 | 1.80518 | element 9 |
| 18 | 1.11299 | 0.286056 | 1.51009 | element 10 |
| 19 | -27.8242 | 0.003799 | air | asphere |
| 20 | 5.38523 | 0.167282 | 1.7136 | element 11 |
| 21 | -3.5453 | 0.003731 | air |  |
| 22 | 5.52585 | 0.18979 | 1.7873 | element 12 |
| 23 | -2.37677 | 1.38267 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | -1 | 2.8166962E-02 | -7.5530319E-03 |
| 19 | -1 | 6.5533496E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 11 in text.md |
| bf | paraxial focus from the last surface |  | 1.38267 | mm | 0.009 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.787.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The distance s1a,b is printed as 0.396517 in the description and 0.369517 in the claim. Used:
  0.369517. The image distance is 1.3913 (printed 1.38267) and the focal length 1.0017, so another
  number of this table must be slightly wrong; the other examples agree to five digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
