# Camera lens, 12 elements, 1 mm, f/1.27

- lens: US4025169A/example-10
- source: US4025169A
- example: Example 10 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.27
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.27, with a half field of
31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.47176 | 0.13078 | 1.62299 | element 1 |
| 2 | 1.43597 | 0.379206 | air |  |
| 3 | 5.0609 | 0.119586 | 1.57376 | element 2 |
| 4 | 1.67312 | 0.327155 | air |  |
| 5 | -12.2972 | 0.204174 | 1.68628 | element 3 |
| 6 | -2.65889 | 0.006045 | air |  |
| 7 | 19.9265 | 0.079438 | 1.48787 | element 4 |
| 8 | 1.03249 | 0.513494 | air |  |
| 9 | -1.06224 | 0.143429 | 1.66526 | element 5 |
| 10 | -1.51053 | 0.006604 | air |  |
| 11 | 4.80894 | 0.310924 | 1.75862 | element 6 |
| 12 | -2.33692 | 0.486479 | air |  |
| 13 | 1.78534 | 0.632408 | 1.744 | element 7 |
| 14 | -4.53844 | 0.14078 | air | asphere |
| 15 | -5.04251 | 0.10496 | 1.80975 | element 8 |
| 16 | 1.92364 | 0.278537 | air |  |
| 17 | 19.36343 | 0.075558 | 1.80518 | element 9 |
| 18 | 1.31773 | 0.208427 | 1.51009 | element 10 |
| 19 | 7.64015 | 0.01847 | air | asphere |
| 20 | 6.67422 | 0.165331 | 1.713 | element 11 |
| 21 | -3.70201 | 0.004403 | air |  |
| 22 | 4.36936 | 0.216561 | 1.78581 | element 12 |
| 23 | -2.11985 | 1.37988 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | -1 | 3.155852E-02 | -1.0934658E-02 |
| 19 | -1 | 7.7432718E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | 1.37988 | mm | 0.001 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.787.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The table was read by an AI from the text of the patent and traced before it was taken.
