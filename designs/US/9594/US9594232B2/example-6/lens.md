# Compact camera lens, 6 elements, 5.28 mm, f/2.3

- lens: US9594232B2/example-6
- source: US9594232B2
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.28
- f_number: 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Ability Enterprise from the patent "Optical lens". It has 6 elements with
12 aspheric surfaces. The focal length is 5.28 mm at f/2.3.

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
| 2 | 4.23 | 0.59 | 1.85 / 48.3 | asphere |
| 3 | 188.53 | 0 | air | asphere |
| 4 | 13.41 | 0.35 | 1.64 / 27.1 | asphere |
| 5 | 2.85 | 0.24 | air | asphere |
| 6 | 19.09 | 0.84 | 1.52 / 52.6 | asphere |
| 7 | -2.84 | 0.08 | air | asphere |
| 8 | 3.7 | 0.35 | 1.59 / 19.1 | asphere |
| 9 | 2.28 | 0.95 | air | asphere |
| 10 | -5.03 | 1.15 | 1.54 / 62.9 | asphere |
| 11 | -1.4 | 0.11 | air | asphere |
| 12 | -50 | 0.93 | 1.53 / 54.4 | asphere |
| 13 | 1.63 | 0.95 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | plane plate |
| 15 | infinity | 0.45 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.82 | 2.231E-02 | -1.16E-02 | 2.203E-03 | -6.473E-04 | 1.129E-04 | 6.934E-06 | 0 |
| 3 | -50 | 6.348E-03 | -6.629E-03 | 6.393E-04 | -3.482E-04 | 1.829E-04 | -3.685E-05 | 0 |
| 4 | 39.95 | -8.118E-03 | -2.196E-03 | 6.955E-04 | 7.575E-05 | -4.229E-05 | 2.353E-05 | 0 |
| 5 | -3.58 | -6.419E-03 | 2.472E-03 | -5.686E-04 | -1.029E-04 | 3.701E-05 | 8.471E-07 | 0 |
| 6 | 43.58 | 1.191E-02 | 9.658E-04 | -5.663E-05 | 1.342E-04 | 6.928E-06 | -2.669E-06 | 0 |
| 7 | -15.07 | -7.458E-03 | 7.064E-03 | -9.183E-04 | -8.443E-05 | 8.98E-05 | 7.883E-06 | 0 |
| 8 | -5.47 | -6.341E-03 | 2.258E-03 | -7.926E-04 | 8.027E-05 | -3.28E-06 | 1.435E-06 | -3.189E-07 |
| 9 | -10.12 | 9.964E-03 | -3.054E-03 | 5.764E-04 | -1.119E-04 | 1.361E-05 | -6.231E-07 | 1.28E-08 |
| 10 | 1.66 | 7.498E-03 | 2.271E-03 | 5.884E-04 | -2.774E-04 | 3.47E-05 | -1.216E-06 | -2.615E-08 |
| 11 | -3.6 | -1.701E-02 | 2.813E-03 | 9.736E-04 | -2.976E-04 | 4.31E-05 | -3.507E-06 | 1.15E-07 |
| 12 | -50 | -1.595E-02 | -2.261E-03 | 1.671E-03 | -4.174E-04 | 4.7E-05 | -1.906E-06 | 7.832E-10 |
| 13 | -7.34 | -1.82E-02 | 2.794E-03 | -3.462E-04 | 2.562E-05 | -1.386E-06 | 5.923E-08 | -1.393E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.28 | mm | 0.08448 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices, radii and spaces are printed with two decimals only, so the focal length and the image
  place follow only roughly.
- The focal length is the printed ratio EFL/TTL times the printed total length TTL of Table 14.
- The space between the first two lenses is printed as 0.00. The sister lens OL4 has 0.11 there and
  the printed total length also asks for more, but no value fits everything; the printed 0.00 is
  kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
