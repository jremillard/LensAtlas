# Camera lens, 12 elements, 1 mm, f/1.25

- lens: US4025169A/example-14
- source: US4025169A
- example: Example 14 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.25, with a half field of
37 degrees.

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
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.47226 | 0.110822 | 1.62299 / 58.06 | element 1 |
| 2 | 1.39191 | 0.386569 | air |  |
| 3 | 7.23358 | 0.11306 | 1.744 / 44.77 | element 2 |
| 4 | 1.74031 | 0.314181 | air |  |
| 5 | -9.78625 | 0.201867 | 1.80518 / 25.43 | element 3 |
| 6 | -2.49382 | 0.004851 | air |  |
| 7 | 2.08322 | 0.097762 | 1.713 / 53.85 | element 4 |
| 8 | 1.14642 | 0.667914 | air |  |
| 9 | -1.27713 | 0.117911 | 1.7283 / 28.68 | element 5 |
| 10 | -2.00964 | 0.009328 | air |  |
| 11 | 5.82914 | 0.554481 | 1.5725 / 57.6 | element 6 |
| 12 | -1.5962 | 0.00597 | air |  |
| 13 | 1.42266 | 0.493286 | 1.744 / 44.77 | element 7 |
| 14 | 26.75841 | 0.070896 | air | asphere |
| 15 | 2.94259 | 0.10709 | 1.7552 / 27.58 | element 8 |
| 16 | 1.34296 | 0.531346 | air |  |
| 17 | -2.51162 | 0.144031 | 1.80518 / 25.43 | element 9 |
| 18 | 1.1631 | 0.304106 | 1.53996 / 59.73 | element 10 |
| 19 | -9.12969 | 0.016791 | air | asphere |
| 20 | 20.38444 | 0.162314 | 1.744 / 44.77 | element 11 |
| 21 | -4.00969 | 0.003731 | air |  |
| 22 | 6.35608 | 0.228733 | 1.78831 / 47.37 | element 12 |
| 23 | -1.83008 | 1.37634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | -1 | 3.8647311E-02 | -6.0783773E-03 |
| 19 | -1 | 1.1772204E-01 | 6.7391168E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 14 in text.md |
| bf | paraxial focus from the last surface |  | 1.37634 | mm | 0.001 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.800.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The distance s23 is damaged in the description; 0.004851 is taken from the claim.
- The table was read by an AI from the text of the patent and traced before it was taken.
