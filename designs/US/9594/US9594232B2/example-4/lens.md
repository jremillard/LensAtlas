# Compact camera lens, 6 elements, 5.24 mm, f/2.3

- lens: US9594232B2/example-4
- source: US9594232B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Ability Enterprise from the patent "Optical lens". It has 6 elements with
12 aspheric surfaces. The focal length is 5.24 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 4.22 | 0.59 | 1.85 / 42.5 | asphere |
| 3 | 212.47 | 0.11 | air | asphere |
| 4 | 13.22 | 0.35 | 1.64 / 23.8 | asphere |
| 5 | 2.86 | 0.27 | air | asphere |
| 6 | 18.74 | 0.85 | 1.53 / 56.1 | asphere |
| 7 | -2.74 | 0.08 | air | asphere |
| 8 | 3.86 | 0.35 | 1.61 / 25.3 | asphere |
| 9 | 2.25 | 0.92 | air | asphere |
| 10 | -5.03 | 1.15 | 1.53 / 60.2 | asphere |
| 11 | -1.4 | 0.1 | air | asphere |
| 12 | -48.75 | 0.9 | 1.53 / 55.4 | asphere |
| 13 | 1.67 | 0.94 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | plane plate |
| 15 | infinity | 0.44 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.11 | 2.218E-02 | -1.166E-02 | 2.154E-03 | -6.934E-04 | 7.624E-05 | -1.851E-05 | 0 |
| 3 | -39.98 | 6.039E-03 | -6.818E-03 | 5.571E-04 | -3.746E-04 | 1.768E-04 | -3.605E-05 | 0 |
| 4 | 43.34 | -7.728E-03 | -2.061E-03 | 7.269E-04 | 8.183E-05 | -4.23E-05 | 2.096E-05 | 0 |
| 5 | -3.55 | -6.3E-03 | 2.53E-03 | -5.717E-04 | -1.174E-04 | 3.042E-05 | -1.374E-07 | 0 |
| 6 | 34.63 | 1.171E-02 | 8.412E-04 | -8.036E-05 | 1.362E-04 | 8.428E-06 | -3.272E-06 | 0 |
| 7 | -15.05 | -7.148E-03 | 7.217E-03 | -8.745E-04 | -7.866E-05 | 8.845E-05 | 6.726E-06 | 0 |
| 8 | -5.55 | -6.409E-03 | 2.245E-03 | -7.957E-04 | 8.029E-05 | -3.16E-06 | 1.483E-06 | -3.074E-07 |
| 9 | -10.06 | 1E-02 | -3.047E-03 | 5.767E-04 | -1.12E-04 | 1.36E-05 | -6.243E-07 | 1.356E-08 |
| 10 | 1.66 | 7.477E-03 | 2.271E-03 | 5.884E-04 | -2.774E-04 | 3.47E-05 | -1.215E-06 | -2.603E-08 |
| 11 | -3.61 | -1.7E-02 | 2.812E-03 | 9.735E-04 | -2.977E-04 | 4.31E-05 | -3.508E-06 | 1.15E-07 |
| 12 | -47.42 | -1.595E-02 | -2.26E-03 | 1.672E-03 | -4.173E-04 | 4.701E-05 | -1.905E-06 | 8.401E-10 |
| 13 | -7.63 | -1.839E-02 | 2.789E-03 | -3.463E-04 | 2.562E-05 | -1.386E-06 | 5.923E-08 | -1.393E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.08384 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices, radii and spaces are printed with two decimals only, so the focal length and the image
  place follow only roughly.
- The focal length is the printed ratio EFL/TTL times the printed total length TTL of Table 14.
- The table was read by an AI from the text of the patent and traced before it was taken.
