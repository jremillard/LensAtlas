# Optical disc lens or collimator, 2 elements, 1.91 mm, f/3.2

- lens: US7428109B2/embodiment-2
- source: US7428109B2
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 3.2
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Sony Corporation from the patent "Image pickup lens system and
image pickup apparatus". It has 2 elements and 4 aspheric surfaces. The focal length is 1.91 mm at
f/3.2, with a half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.13 | air |  |
| 2 | 2.2594 | 0.98 | 1.53 / 55.7 | element 1, asphere |
| 3 | -0.5232 | 0.34 | air | asphere |
| 4 | -0.3053 | 0.53 | 1.59 / 29.9 | element 2, asphere |
| 5 | -0.7156 | 0.56 | air | asphere |
| 6 | infinity | 0.21 | 1.52 / 64.1 |  |
| 7 | infinity | 0.1 | air |  |
| 8 | infinity | 0.010556 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -19.997305 | -2.9352E-01 | 6.4064E-02 | -1.773E+01 | 1.0827E+01 |
| 3 | -2.967407 | -1.2639E+00 | 1.4651E+00 | -1.9914E+00 | -1.0016E+00 |
| 4 | -1.598736 | -4.4386E-01 | 1.5067E+00 | -4.86E+00 | 7.483E+00 |
| 5 | -1.260639 | 4.3073E-01 | 1.8975E-01 | -4.953E-01 | 3.3053E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.92697). The
  patent means something else, or the number was misread.
