# Optical disc lens or collimator, 2 elements, 1.63 mm, f/3.2

- lens: US7428109B2/embodiment-1
- source: US7428109B2
- example: Embodiment 1, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 3.2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Sony Corporation from the patent "Image pickup lens system and
image pickup apparatus". It has 2 elements and 4 aspheric surfaces. The focal length is 1.63 mm at
f/3.2, with a half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.08 | air |  |
| 2 | 4.6122 | 0.6 | 1.53 / 55.7 | element 1, asphere |
| 3 | -0.5233 | 0.38 | air | asphere |
| 4 | -0.2688 | 0.3 | 1.61 / 26.3 | element 2, asphere |
| 5 | -0.4582 | 0.7 | air | asphere |
| 6 | infinity | 0.21 | 1.52 / 64.1 |  |
| 7 | infinity | 0.1 | air |  |
| 8 | infinity | 0.000103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -10.12644 | -1.2725E+00 | -6.0458E+00 | -5.6798E+00 | -9.0944E+02 |
| 3 | 0.09111 | 3.2697E-03 | -1.075E+00 | 9.8043E-01 | 2.751E+01 |
| 4 | -0.78552 | -1.245E+00 | 1.4365E+01 | 4.6084E+01 | -1.3656E+02 |
| 5 | -0.99276 | -4.569E-01 | 1.9558E+00 | 9.1589E+00 | -1.5864E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.64018). The
  patent means something else, or the number was misread.
